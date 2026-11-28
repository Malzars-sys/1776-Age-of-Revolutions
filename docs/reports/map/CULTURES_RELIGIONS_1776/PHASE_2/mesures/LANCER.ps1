param(
    [Parameter(Mandatory=$true)][string]$Profile,
    [int]$MaxMinutes=25,
    [string]$StopAfterLogMarker, [switch]$DebugMode, [switch]$HandsOff, [switch]$StopAtDay14
)
$ErrorActionPreference = 'Stop'
$profilePath = (Resolve-Path -LiteralPath $Profile).Path
$allowed = (Resolve-Path -LiteralPath (Join-Path (Split-Path -Parent $PSScriptRoot) 'profiles')).Path
if (!$profilePath.StartsWith($allowed+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {
    throw 'Use an isolated test profile.'
}
if (Get-Process -Name victoria3 -ErrorAction SilentlyContinue) {
    throw 'Close the previous test process before starting another.'
}

$exe = 'C:\Program Files (x86)\Steam\steamapps\common\Victoria 3\binaries\victoria3.exe'
$hash = (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
if ($hash -ne '57C4950E9F1046D61729E8FAEEDBBDBB7AA30FF2A45788217285EB735491AD36') {
    throw 'This validation profile expects Steam 1.15.2.'
}
$launchArgs = @("--userdir=$profilePath") + @(if ($DebugMode) { "-debug_mode" }; if ($HandsOff) { "-handsoff" })
$child = Start-Process -FilePath $exe -ArgumentList $launchArgs -WorkingDirectory (Split-Path -Parent $exe) -WindowStyle Hidden -PassThru -RedirectStandardOutput "$profilePath/stdout_trial.txt" -RedirectStandardError "$profilePath/stderr_trial.txt"
$clock = [Diagnostics.Stopwatch]::StartNew()
$proof = Join-Path $profilePath 'witnesses'
[void][IO.Directory]::CreateDirectory($proof)
@{
    pid = $child.Id
    exe = $exe
    exe_sha256 = $hash
    profile = $profilePath
    arguments = $launchArgs
    started_utc = [DateTimeOffset]::UtcNow.ToString('o')
} | ConvertTo-Json | Out-File -FilePath "$proof/LAUNCH.json" -Encoding utf8 -NoClobber
$filesSeen = @{}
$nextMeasurement = 0
$nextMarkerCheck = 0
$stopReason = "process-exited"
$forcedTermination = $false

try {
    $markerLines = [Collections.Generic.HashSet[string]]::new()
    while (!$child.HasExited -and $clock.Elapsed.TotalMinutes -lt $MaxMinutes -and !(Test-Path -LiteralPath "$profilePath/STOP_TEST")) {
        if ($clock.Elapsed.TotalSeconds -ge $nextMeasurement) {
            $child.Refresh()
            [pscustomobject]@{
                elapsed_s = [math]::Round($clock.Elapsed.TotalSeconds, 2)
                time_utc = [DateTimeOffset]::UtcNow.ToString('o')
                cpu_s = [math]::Round($child.TotalProcessorTime.TotalSeconds, 2)
                working_set_mib = [math]::Round($child.WorkingSet64 / 1MB, 1)
            } | Export-Csv -LiteralPath "$proof/PROCESS.csv" -Append -NoTypeInformation -Encoding utf8
            $nextMeasurement += 3
        }
        foreach ($logFile in Get-ChildItem -LiteralPath "$profilePath/logs" -Filter 'debug*.log' -File -ErrorAction SilentlyContinue) {
            foreach ($match in (Select-String -LiteralPath $logFile.FullName -SimpleMatch 'AOR1776P2|DAY|' -ErrorAction SilentlyContinue)) {
                $line = $match.Line
                if ($line.Contains('AOR1776P2|DAY|') -and $markerLines.Add($line)) {
                    Add-Content -LiteralPath "$proof/MILESTONES.txt" -Value $line -Encoding utf8
                }
            }
        }
        if ($StopAtDay14 -and ($markerLines | Where-Object { $_.Contains('AOR1776P2|DAY|14|') } | Select-Object -First 1)) {
            $stopReason = "marker"
            break
        }
        foreach($save in Get-ChildItem -File -LiteralPath "$profilePath/save games" -Filter '*.v3' -ErrorAction SilentlyContinue) {
            $stamp = $save.LastWriteTimeUtc.Ticks
            if ($filesSeen[$save.FullName] -eq $stamp -or ([DateTime]::UtcNow-$save.LastWriteTimeUtc).TotalSeconds -lt 2) {
                continue
            }
            try {
                $locked = [IO.File]::Open($save.FullName,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::Read)
            } catch [IO.IOException] { continue }
            try {
                $destination = Join-Path $proof ($stamp.ToString() + '_' + $save.Name)
                $sink = [IO.File]::Open($destination,[IO.FileMode]::CreateNew)
                try { $locked.CopyTo($sink) } finally { $sink.Dispose() }
                $filesSeen[$save.FullName] = $stamp
                "Save: $destination  at $([int]$clock.Elapsed.TotalSeconds)s"
                $stream = [IO.File]::OpenRead($destination)
                try {
                    $header = [byte[]]::new(2048)
                    $read = $stream.Read($header,0,$header.Length)
                    $preview = [Text.Encoding]::ASCII.GetString($header,0,$read)
                } finally { $stream.Dispose() }
                if ($preview -match 'game_date=1776\.7\.1(?:\D|$)') { $stopReason = "marker"; break }

            } finally {
                $locked.Dispose()
            }
        }
        if ($stopReason -eq 'marker') { break }
        if ($StopAfterLogMarker -and $clock.Elapsed.TotalSeconds -ge $nextMarkerCheck) {
            $nextMarkerCheck = $clock.Elapsed.TotalSeconds + 3
            $logs = @(Get-Item -LiteralPath "$profilePath/logs/custom_automated_stats.log" -ErrorAction SilentlyContinue)
            if (@($logs | Select-String -SimpleMatch -Pattern $StopAfterLogMarker -List -ErrorAction SilentlyContinue).Count -gt 0) { $stopReason = "marker"; break }
        }
        Start-Sleep -Seconds 1
        $child.Refresh()
    }
} finally {
    if (!$child.HasExited) {
        if ($stopReason -ne "marker") {
            $stopReason = if (Test-Path -LiteralPath "$profilePath/STOP_TEST") { "native-witness" } else { "time-limit" }
        }
        [void]$child.CloseMainWindow()
        if (!$child.WaitForExit(15000)) {
            $forcedTermination = $true
            $child.Kill()
            [void]$child.WaitForExit(5000)
        }
    }
    @{ exit = $child.ExitCode; elapsed_s = $clock.Elapsed.TotalSeconds; stop_reason = $stopReason; forced_termination = $forcedTermination } |
        ConvertTo-Json | Out-File -FilePath "$proof/EXIT.json" -Encoding utf8 -NoClobber
}
