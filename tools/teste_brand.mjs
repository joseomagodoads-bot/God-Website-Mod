#!/usr/bin/env node
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { contrast, hexColor, searchCatalog, preset, validateCatalogs, run } from '../skills/god-website-mode/scripts/brand.mjs';
import { FONT_CATALOG } from '../skills/god-website-mode/references/brand/brand_fonts_100.mjs';

assert.equal(contrast('#000', '#fff').ratio, 21);
assert.equal(contrast('#123456', '#123456').ratio, 1);
assert.equal(contrast('#fff', '#6366f1').normalTextAA, false);
assert.equal(contrast('#fff', '#6366f1').largeTextAA, true);
assert.equal(contrast('#000', '#fff').ratio, contrast('#fff', '#000').ratio);
assert.equal(hexColor('#AbC'), '#AABBCC');
for (const invalid of ['red', '#0000', '#00000000', '#GG0000', ' #fff', null]) assert.throws(() => contrast(invalid, '#fff'));

assert.equal(searchCatalog('fonts').returned, 5);
assert.equal(searchCatalog('colors').returned, 5);
assert.equal(searchCatalog('fonts', { name: 'inter' }).results[0].name, 'Inter');
assert.equal(searchCatalog('fonts', { search: 'impossível não há' }).total, 0);
assert.ok(searchCatalog('fonts', { search: 'geométrica', role: 'marca' }).total > 0);
assert.ok(searchCatalog('fonts', { role: 'texto', category: 'serif' }).results.every(f => f.role === 'texto' && f.category === 'serif'));
assert.equal(searchCatalog('colors', { name: 'Tailwind Indigo 500' }).results[0].computedContrast.normalTextAA, false);
for (const options of [{limit: 0}, {limit: 101}, {limit: 1.5}, {role: 'banana'}, {category: 'banana'}, {sector: 'tech'}, {unknown: 1}]) assert.throws(() => searchCatalog('fonts', options));
assert.throws(() => searchCatalog('colors', {role: 'texto'}));

const fontPreset = preset('fonts', 'luxo_editorial');
assert.equal(fontPreset.fonts.length, 3);
assert.ok(fontPreset.fonts.every(f => f.license.includes('não informada') && f.loading.includes('não testado')));
assert.equal(preset('fonts').presets.length, 8);
assert.equal(preset('colors').presets.length, 8);
assert.throws(() => preset('colors', 'not-a-preset'));
for (const name of preset('colors').presets) {
  const result = preset('colors', name);
  assert.equal(result.checks.length, 8);
  assert.ok(Object.values(result.onColors).every(check => check.normalTextAA));
}

const validation = validateCatalogs();
assert.deepEqual(validation.errors, []);
assert.equal(validation.counts.fonts, 100);
assert.equal(validation.counts.colors, 100);
assert.deepEqual(validation.warnings.map(w => w.name), ['Adobe Red', 'Coca-Cola Red', 'Alipay Trust Blue', 'Tailwind Indigo 500']);
const broken = structuredClone(FONT_CATALOG);
broken[0].googleFontsParam = 'Nonexistent:wght@400';
broken[1].id = broken[0].id;
broken[2].cssFamily = 'Oswald';
const errors = validateCatalogs(broken).errors.join('\n');
assert.match(errors, /IDs duplicados/);
assert.match(errors, /CSS2 inconsistente/);
assert.match(errors, /fallback ausente/);

assert.throws(() => run(['fonts', '--limit']));
assert.throws(() => run(['fonts', '--limit', '1', '--limit', '2']));
assert.throws(() => run(['validate', 'extra']));
const cli = fileURLToPath(new URL('../skills/god-website-mode/scripts/brand.mjs', import.meta.url));
const invoke = args => spawnSync(process.execPath, [cli, ...args], {encoding: 'utf8'});
assert.equal(invoke(['validate']).status, 0);
assert.equal(invoke(['contrast', '#000', '#fff']).status, 0);
assert.equal(invoke(['contrast', '#fff', '#6366f1']).status, 1);
assert.equal(invoke(['presets', 'fonts', 'missing']).status, 2);
assert.equal(JSON.parse(invoke(['colors', '--limit', '2']).stdout).returned, 2);
console.log('Brand: dados, consulta, presets, contraste sem arredondamento e CLI OK.');
