const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const html = fs.readFileSync(process.argv[2], 'utf8');
const baseline = fs.readFileSync(process.argv[3], 'utf8');
function dataset(document) {
  const [, json] = document.match(/<script id="dataset" type="application\/json">([\s\S]*?)<\/script>/);
  return JSON.parse(json);
}
const data = dataset(html);
const original = dataset(baseline);
for (const [id, scenario] of Object.entries(original.scenarios)) {
  assert.deepEqual(data.scenarios[id], scenario, id);
}
const [, source] = html.match(/<script>([\s\S]*?)<\/script>/);
new vm.Script(source);
const filter = source.match(/function visibleState\(key, state\) \{[\s\S]*?\n\}/)[0];
const detail = source.match(/function showPhaseDelta\(\)\s*\{[\s\S]*?\n\}/)[0];
const option = { value: '' };
const context = vm.createContext({ data, changeMode: option });
vm.runInContext(filter, context);

const states = Object.entries(data.scenarios.phase8.states);
assert.equal(states.length, 677);
for (const id of Object.keys(data.filters8)) {
  option.value = id;
  const shown = states.filter(([key, state]) => context.visibleState(key, state)).map(([key]) => key);
  const declared = states.filter(([key]) => data.changes8[key]?.facets.includes(id)).map(([key]) => key);
  assert.deepEqual(shown, declared, id);
  const label = html.match(new RegExp(`<option value="${id}">([^<]+)</option>`))[1];
  assert.ok(label.endsWith(`(${declared.length})`), id);
}
for (const [filterName, state] of [
  ['p8_north', 'STATE_OKLAHOMA'],
  ['p8_central', 'STATE_PANAMA'],
  ['p8_south', 'STATE_ARAUCANIA'],
  ['p8_homeland', 'STATE_MISSOURI'],
  ['p8_cherokee', 'STATE_ARKANSAS'],
  ['p8_middle_east', 'STATE_URMIA'],
  ['p8_zaydi', 'STATE_YEMEN'],
  ['p8_pending', 'STATE_ORAN'],
  ['p7_indigenous', 'STATE_ARIZONA'],
]) {
  option.value = filterName;
  assert.equal(context.visibleState(state, data.scenarios.phase8.states[state]), true, filterName);
}
const exact = data.changes8.STATE_YEMEN.exact8;
assert.equal(exact.reduce((sum, row) => sum + row[5], 0), 543147);
assert.ok(exact.every(row => row[4] === 'aor1776_zaydi' && row[8].startsWith('https://')));
assert.ok(data.changes8.STATE_OKLAHOMA.removed.includes('cherokee'));
assert.equal(data.scenarios.phase8.countries.C81.religion, 'aor1776_garifuna_religion');

function createElement(tag) {
  return {
    tag,
    children: [],
    append(...items) { this.children.push(...items); },
    replaceChildren() { this.children.length = 0; },
  };
}
const panel = createElement('section');
Object.assign(context, {
  document: { createElement }, el: () => panel, period: { value: 'phase8' },
  selected: 'STATE_OKLAHOMA', format: new Intl.NumberFormat('fr-FR'),
});
vm.runInContext(detail + '\nshowPhaseDelta();', context);
assert.equal(panel.children[0].textContent, 'Phase 7 → phase 8');
const list = panel.children[1].children;
assert.ok(list.some(item => item.children[0]?.href?.includes('taovaya-indians')));
assert.ok(list.some(item => item.textContent?.includes('Cultures principales')));
assert.ok(list.some(item => item.textContent?.includes('Patrie retirée')));
console.log(`${Object.keys(data.scenarios).length} scenarios, ${Object.keys(data.filters8).length} filters, ${states.length} regions`);
