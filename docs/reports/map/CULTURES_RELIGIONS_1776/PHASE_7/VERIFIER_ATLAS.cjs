const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const html = fs.readFileSync(process.argv[2], 'utf8');
const [, embedded] = html.match(/<script id="dataset" type="application\/json">([\s\S]*?)<\/script>/);
const [, source] = html.match(/<script>([\s\S]*?)<\/script>/);
new vm.Script(source);

const data = JSON.parse(embedded);
const filterCode = source.match(/function visibleState\(key, state\) \{[\s\S]*?\n\}/)[0];
const scenarios = data.scenarios;
const states = Object.entries(scenarios.phase7.states);
const context = vm.createContext({ data, changeMode: { value: '' } });
vm.runInContext(filterCode, context);

for (const id of Object.keys(data.filters7)) {
  context.changeMode.value = id;
  const actual = states.filter(([key, state]) => context.visibleState(key, state)).map(([key]) => key);
  const expected = states.filter(([key]) => data.changes7[key]?.facets.includes(id)).map(([key]) => key);
  assert.deepEqual(actual, expected, id);
  assert.match(html, new RegExp(`value="${id}">[^<]+ \\(${expected.length}\\)`));
}

for (const [filter, key, expected] of [
  ['p7_names', 'STATE_NORTH_ISLAND', true],
  ['p7_protestant', 'STATE_TENNESSEE', true],
  ['p7_orthodox', 'STATE_ALASKA', true],
  ['p7_indigenous', 'STATE_ARIZONA', true],
  ['p7_islam', 'STATE_YEMEN', true],
  ['p7_pending', 'STATE_TRAVANCORE', true],
  ['p7_catholic', 'STATE_WEST_MICRONESIA', false],
  ['p6_religion', 'STATE_HOKKAIDO', true],
]) {
  context.changeMode.value = filter;
  assert.equal(context.visibleState(key, scenarios.phase7.states[key]), expected, filter);
}

assert.equal(scenarios.phase7.countries.ZAI.religion, 'aor1776_zaydi');
assert.equal(scenarios.phase7.religions.aor1776_maori_religion.fr, 'Māori');
assert.equal(scenarios.phase6.religions.aor1776_maori_religion.fr, 'Religion traditionnelle māorie');
console.log(`JavaScript parsed, ${Object.keys(data.filters7).length} filters verified across ${states.length} map regions`);
