# Icônes des ressources minières · 30 novembre 2026

| Export | Master et origine |
| --- | --- |
| Bauxite, calcaire, phosphate | [Bauxite](masters/bauxite.png), [calcaire](masters/limestone.png) et [phosphate](masters/phosphate.png). Trois illustrations originales générées ensemble, avec pioche en diagonale à la demande du mainteneur, détourées puis montées sur un médaillon circulaire commun. |
| Trait du cuivre | [Médaillon cuivre](masters/copper.png). Réemploi du dessin de cuivre rouge du mod, centré sur le même médaillon. |
| Bien et icône de texte du cuivre | Minerai cuivré vanilla à son chemin d’origine `gfx/interface/icons/goods_icons/copper.dds`. Le bien et `@copper!` chargent ce DDS de 256 × 256 et neuf niveaux mip, identique en 1.15.0 et 1.15.2. La surcharge issue du [master de quincaillerie de cuivre](../../../../workshop_assets/source/hardware_pm_icons/02_copper_brass_red.png) a été retirée à la demande du mainteneur. |
| Bâtiment minier du cuivre | Le bâtiment charge l’illustration vanilla à son chemin d’origine `gfx/interface/icons/building_icons/copper_mine.dds`. La surcharge locale initialement ajoutée a été retirée à la demande du mainteneur. |

Les quatre médaillons sont exportés en 150 × 150. Ils emploient A8R8G8B8 et une chaîne complète de mipmaps. Les maîtres sont enregistrés avec leurs empreintes dans le [registre](../source_registry.json).

Vérification reproductible des quatre exports depuis la racine du dépôt.

```powershell
foreach ($asset in '1776_bauxite_region','1776_limestone_region','1776_phosphate_region','1776_copper_region') {
    node tools/rebuild_asset_icons.cjs --verify "--asset=$asset"
}
```
