#!/usr/bin/env node
// Consulta local: não baixa fontes, não modifica sites e não aprova acessibilidade por preset.
import { pathToFileURL } from 'node:url';
import { FONT_CATALOG, RECOMMENDED_PAIRINGS, DEFAULT_FONTS_BY_ROLE } from '../references/brand/brand_fonts_100.mjs';
import { COLOR_CATALOG, PALETTE_PRESETS } from '../references/brand/brand_colors_100.mjs';

const notice = 'Referências do usuário, sem verificação online. A identidade do cliente prevalece; presets são opcionais.';
const normalized = value => String(value).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const unique = values => [...new Set(values)];

export function hexColor(value) {
  if (typeof value !== 'string' || !/^#(?:[0-9a-f]{3}|[0-9a-f]{6})$/i.test(value)) {
    throw new Error(`Cor inválida: ${value}. Use #RGB ou #RRGGBB opaco.`);
  }
  return (value.length === 4 ? '#' + [...value.slice(1)].map(c => c + c).join('') : value).toUpperCase();
}

function luminance(hex) {
  const values = hexColor(hex).slice(1).match(/../g).map(v => parseInt(v, 16) / 255)
    .map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
  return values[0] * 0.2126 + values[1] * 0.7152 + values[2] * 0.0722;
}

export function contrast(text, background) {
  const a = luminance(text), b = luminance(background);
  const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
  return { text: hexColor(text), background: hexColor(background), ratio,
    normalTextAA: ratio >= 4.5, largeTextAA: ratio >= 3, nonText3to1: ratio >= 3 };
}

function fontInfo(font) {
  return { ...font,
    specimenUrl: `https://fonts.google.com/specimen/${encodeURIComponent(font.name).replace(/%20/g, '+')}`,
    cssUrl: `https://fonts.googleapis.com/css2?family=${font.googleFontsParam}&display=swap`,
    loading: 'não testado; conferir arquivo/rede, pesos e acentos no navegador',
    license: 'não informada no arquivo original; verificar licença da fonte selecionada antes de distribuir',
    fallback: 'cssFamily inclui reserva de sistema; testar layout com a fonte web bloqueada' };
}

function colorInfo(color) {
  const { contrastRatio: suppliedContrastRatio, ...rest } = color;
  return { ...rest, suppliedContrastRatio,
    computedContrast: contrast(color.recommendedTextOnColor, color.hex),
    sourceVerification: 'atribuição e URL recebidas no catálogo; não verificadas online' };
}

export function searchCatalog(kind, options = {}) {
  if (!['fonts', 'colors'].includes(kind)) throw new Error('Use fonts ou colors.');
  const catalog = kind === 'fonts' ? FONT_CATALOG : COLOR_CATALOG;
  for (const key of Object.keys(options)) {
    if (!['search', 'name', 'role', 'category', 'sector', 'limit'].includes(key)) throw new Error(`Opção desconhecida: --${key}`);
  }
  if (kind === 'fonts' && options.sector) throw new Error('--sector só se aplica a colors.');
  if (kind === 'colors' && options.role) throw new Error('--role só se aplica a fonts.');
  const limit = options.limit === undefined ? 5 : Number(options.limit);
  if (!Number.isInteger(limit) || limit < 1 || limit > 100) throw new Error('--limit deve ser inteiro entre 1 e 100.');
  for (const key of ['role', 'category', 'sector']) {
    if (options[key] && !catalog.some(row => normalized(row[key]) === normalized(options[key]))) {
      throw new Error(`${key} desconhecido. Opções: ${unique(catalog.map(row => row[key]).filter(Boolean)).join(', ')}`);
    }
  }
  const rows = catalog.filter(row => {
    for (const key of ['name', 'role', 'category', 'sector']) {
      if (options[key] && normalized(row[key]) !== normalized(options[key])) return false;
    }
    return !options.search || normalized([row.name, row.category, row.role, row.sector, row.vibe].join(' ')).includes(normalized(options.search));
  });
  return { notice, total: rows.length, returned: Math.min(rows.length, limit),
    results: rows.slice(0, limit).map(kind === 'fonts' ? fontInfo : colorInfo) };
}

export function preset(kind, name) {
  if (!['fonts', 'colors'].includes(kind)) throw new Error('Use presets fonts ou presets colors.');
  const source = kind === 'fonts' ? RECOMMENDED_PAIRINGS : PALETTE_PRESETS;
  if (!name) return { notice, kind, presets: Object.keys(source) };
  if (!Object.hasOwn(source, name)) throw new Error(`Preset desconhecido: ${name}. Nenhum default foi aplicado.`);
  const selected = source[name];
  if (kind === 'fonts') return { notice, kind, name,
    instruction: 'Selecione apenas as famílias/pesos necessários. Uma ou duas famílias podem atender os três papéis; não carregue três por obrigação.',
    roles: selected, fonts: unique(Object.values(selected)).map(n => fontInfo(FONT_CATALOG.find(f => f.name === n))) };
  const checks = [];
  for (const background of ['background', 'surface']) {
    checks.push({ use: `text/${background}`, ...contrast(selected.text, selected[background]) });
    for (const foreground of ['primary', 'secondary', 'accent']) {
      checks.push({ use: `${foreground}/${background} (se usado como texto)`, ...contrast(selected[foreground], selected[background]) });
    }
  }
  const onColors = {};
  for (const token of ['primary', 'secondary', 'accent']) {
    const candidates = ['#FFFFFF', '#000000'].map(c => contrast(c, selected[token]));
    onColors[token] = candidates.sort((a, b) => b.ratio - a.ratio)[0];
  }
  return { notice, kind, name, palette: selected, checks, onColors,
    limitation: 'Razões para cores sólidas opacas. Verificar uso real, hover/foco/disabled, tema escuro e texto sobre imagens; border não é aprovado como indicador funcional.' };
}

export function validateCatalogs(fonts = FONT_CATALOG, colors = COLOR_CATALOG, pairs = RECOMMENDED_PAIRINGS, palettes = PALETTE_PRESETS) {
  const errors = [], warnings = [];
  for (const [kind, catalog] of [['fonts', fonts], ['colors', colors]]) {
    if (catalog.length !== 100) errors.push(`${kind}: esperado 100, recebido ${catalog.length}`);
    if (unique(catalog.map(r => r.id)).length !== catalog.length) errors.push(`${kind}: IDs duplicados`);
    if (unique(catalog.map(r => normalized(r.name))).length !== catalog.length) errors.push(`${kind}: nomes duplicados`);
    for (const row of catalog) if (!Number.isInteger(row.id) || !row.name || !row.category) errors.push(`${kind}: registro incompleto ${row.id}`);
  }
  for (const font of fonts) {
    if (!['marca', 'subtitulo', 'texto'].includes(font.role)) errors.push(`${font.name}: papel inválido`);
    if (!Array.isArray(font.weights) || !font.weights.length || font.weights.some(w => !Number.isInteger(w) || w < 1 || w > 1000)) errors.push(`${font.name}: pesos inválidos`);
    if (typeof font.cssFamily !== 'string' || !/,(?:.*)(?:sans-serif|serif|monospace|cursive)$/.test(font.cssFamily)) errors.push(`${font.name}: fallback ausente`);
    const expected = `${font.name.replace(/ /g, '+')}:wght@${(font.weights || []).join(';')}`;
    if (font.googleFontsParam !== expected) errors.push(`${font.name}: parâmetro CSS2 inconsistente`);
  }
  for (const [name, pair] of Object.entries({ ...pairs, _original_defaults: DEFAULT_FONTS_BY_ROLE })) {
    for (const role of ['marca', 'subtitulo', 'texto']) {
      if (!fonts.some(f => f.name === pair[role] && f.role === role)) errors.push(`${name}/${role}: fonte ausente ou papel diferente`);
    }
  }
  for (const color of colors) {
    try {
      const check = contrast(color.recommendedTextOnColor, color.hex);
      if (!check.normalTextAA) warnings.push({ name: color.name, issue: 'texto recomendado abaixo de 4.5:1', ...check });
      const rgb = hexColor(color.hex).slice(1).match(/../g).map(v => parseInt(v, 16));
      if (color.rgb !== `rgb(${rgb.join(', ')})`) errors.push(`${color.name}: RGB inconsistente`);
      if (typeof color.contrastRatio !== 'number' || Math.abs(check.ratio - color.contrastRatio) > 0.02) warnings.push({ name: color.name, issue: 'razão fornecida diverge do cálculo', supplied: color.contrastRatio, computed: check.ratio });
      if (!/^https:\/\//.test(color.sourceUrl || '') || !color.source) errors.push(`${color.name}: proveniência ausente`);
    } catch (error) { errors.push(`${color.name}: ${error.message}`); }
  }
  for (const [name, palette] of Object.entries(palettes)) {
    for (const token of ['primary', 'secondary', 'accent', 'background', 'surface', 'text', 'border']) {
      try { hexColor(palette[token]); } catch { errors.push(`${name}/${token}: cor inválida`); }
    }
  }
  return { notice, scope: 'consistência local dos dados; disponibilidade e licença não verificadas',
    counts: { fonts: fonts.length, colors: colors.length, fontPresets: Object.keys(pairs).length, colorPresets: Object.keys(palettes).length },
    errors, warnings };
}

export function run(argv) {
  const [command, ...args] = argv;
  if (!command || command === '--help' || command === 'help') return { notice,
    commands: ['fonts [--name N | --search Q] [--role marca|subtitulo|texto] [--category C] [--limit 1..100]',
      'colors [--name N | --search Q] [--category C] [--sector S] [--limit 1..100]',
      'presets fonts|colors [nome]', 'contrast "#texto" "#fundo"', 'validate'],
    defaultLimit: 5, categories: { fonts: unique(FONT_CATALOG.map(f => f.category)), colors: unique(COLOR_CATALOG.map(c => c.category)) } };
  if (command === 'fonts' || command === 'colors') {
    const options = {};
    for (let i = 0; i < args.length; i += 2) {
      if (!args[i].startsWith('--') || !args[i + 1] || args[i + 1].startsWith('--')) throw new Error('Cada opção requer um valor. Use --help.');
      const key = args[i].slice(2);
      if (Object.hasOwn(options, key)) throw new Error(`Opção repetida: --${key}`);
      options[key] = args[i + 1];
    }
    return searchCatalog(command, options);
  }
  if (command === 'presets' && args.length >= 1 && args.length <= 2) return preset(...args);
  if (command === 'contrast' && args.length === 2) return contrast(...args);
  if (command === 'validate' && args.length === 0) return validateCatalogs();
  throw new Error('Comando ou argumentos inválidos. Use --help.');
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    const result = run(process.argv.slice(2));
    console.log(JSON.stringify(result, null, 2));
    if (result.errors?.length || (process.argv[2] === 'contrast' && !result.normalTextAA)) process.exitCode = 1;
  } catch (error) {
    console.error(error.message);
    process.exitCode = 2;
  }
}
