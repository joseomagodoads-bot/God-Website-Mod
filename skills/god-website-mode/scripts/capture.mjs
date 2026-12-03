#!/usr/bin/env node
// capture.mjs: evidências renderizadas para o God Website Mode (VAL-002, VAL-005, VAL-008,
// VAL-009, VAL-010, VAL-021, VAL-022, VAL-029). Requer Playwright (`npm i -D playwright`
// e `npx playwright install chromium`) ou um Chrome instalado (use --canal chrome).
//
// O relatório é evidência técnica parcial: ele não substitui olhar as capturas nem
// executar os fluxos (diretiva, regra 7).

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const AJUDA = `
Uso:
  node capture.mjs --url http://localhost:5173 [opções]
  node capture.mjs --dir dist [opções]          (serve a pasta estática num servidor local)

Opções:
  --rotas "/,/sobre,/contato"     rotas a capturar (padrão: "/")
  --viewports "390x844,1440x900"  larguras x alturas (padrão: .gwm/projeto.json > viewports,
                                   ou 320x720,390x844,768x1024,1440x900)
  --saida <pasta>                  destino (padrão: .gwm/evidencias/captura-<data>)
  --secoes "<seletor CSS>"         captura extra de regiões; por padrão, só página completa
  --dobra                          captura extra da primeira dobra
  --teclado <N>                    percorre N Tabs e aponta foco oculto (padrão 25; 0 desativa)
  --tema light|dark                emula o tema do sistema (padrão light)
  --reduced-motion                 emula prefers-reduced-motion: reduce (VAL-022)
  --bloquear-fontes                bloqueia arquivos de fonte para testar o fallback (VAL-009)
  --toque                          contexto com toque (hasTouch/isMobile) para larguras < 1024 (VAL-018)
  --esperar <ms>                   espera extra antes de capturar (padrão 400)
  --spa                            com --dir: rotas desconhecidas servem index.html
  --navegador chromium|firefox|webkit   (padrão chromium)
  --canal chrome|msedge            usa o navegador instalado no sistema
  --executavel <caminho>           caminho de um Chromium/Chrome específico
  --sem-secoes                     só a captura completa de cada rota
  --estrito                        termina com código 1 se encontrar qualquer problema
`;

export function lerArgs(argv) {
  const a = { rotas: '/', esperar: 400, navegador: 'chromium', teclado: 25, tema: 'light' };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    const prox = () => argv[++i];
    switch (k) {
      case '--help': case '-h': a.ajuda = true; break;
      case '--url': a.url = prox(); break;
      case '--dir': a.dir = prox(); break;
      case '--rotas': case '--routes': a.rotas = prox(); break;
      case '--viewports': a.viewports = prox(); break;
      case '--saida': case '--out': a.saida = prox(); break;
      case '--secoes': case '--sections': a.secoes = prox(); break;
      case '--reduced-motion': a.reduced = true; break;
      case '--bloquear-fontes': case '--block-fonts': a.semFontes = true; break;
      case '--toque': case '--touch': a.toque = true; break;
      case '--esperar': case '--wait': a.esperar = Number(prox()); break;
      case '--spa': a.spa = true; break;
      case '--navegador': case '--browser': a.navegador = prox(); break;
      case '--canal': case '--channel': a.canal = prox(); break;
      case '--executavel': case '--executable': a.executavel = prox(); break;
      case '--sem-secoes': a.semSecoes = true; break;
      case '--dobra': a.dobra = true; break;
      case '--teclado': a.teclado = Number(prox()); break;
      case '--tema': a.tema = prox(); break;
      case '--estrito': case '--strict': a.estrito = true; break;
      default: throw new Error(`Opção desconhecida: ${k}`);
    }
  }
  if (!Number.isInteger(a.teclado) || a.teclado < 0 || a.teclado > 200) throw new Error('--teclado deve ser inteiro entre 0 e 200.');
  if (!['light', 'dark'].includes(a.tema)) throw new Error('--tema deve ser light ou dark.');
  return a;
}

async function carregarPlaywright() {
  const tentativas = [];
  try { return await import('playwright'); } catch (e) { tentativas.push('import padrão'); }
  try { return createRequire(path.join(process.cwd(), 'noop.js'))('playwright'); } catch (e) { tentativas.push('projeto atual'); }
  try {
    const raizGlobal = execSync('npm root -g', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    return createRequire(path.join(raizGlobal, 'noop.js'))('playwright');
  } catch (e) { tentativas.push('npm global'); }
  console.error('Playwright não encontrado (' + tentativas.join(', ') + ').\n' +
    'Instale no projeto: npm i -D playwright && npx playwright install chromium\n' +
    'Ou use o navegador/MCP disponível no seu ambiente e registre o ambiente da evidência (VAL-002).');
  process.exit(3);
}

const MIME = {
  '.html': 'text/html; charset=utf-8', '.htm': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
  '.webp': 'image/webp', '.avif': 'image/avif', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.woff': 'font/woff',
  '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.webm': 'video/webm', '.txt': 'text/plain; charset=utf-8',
  '.pdf': 'application/pdf', '.xml': 'application/xml', '.webmanifest': 'application/manifest+json',
};

function servirPasta(dir, spa) {
  const raiz = path.resolve(dir);
  const servidor = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    let arq = path.join(raiz, rel);
    if (!arq.startsWith(raiz)) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(arq) && fs.statSync(arq).isDirectory()) arq = path.join(arq, 'index.html');
    if (!fs.existsSync(arq) && fs.existsSync(arq + '.html')) arq = arq + '.html';
    let status = 200;
    if (!fs.existsSync(arq)) {
      if (spa && !path.extname(rel)) arq = path.join(raiz, 'index.html');
      else { status = 404; arq = path.join(raiz, '404.html'); }
    }
    if (!fs.existsSync(arq)) { res.writeHead(404, { 'content-type': 'text/plain' }); return res.end('404'); }
    res.writeHead(status, { 'content-type': MIME[path.extname(arq).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(arq).pipe(res);
  });
  return new Promise((ok) => servidor.listen(0, '127.0.0.1', () => ok(servidor)));
}

export function viewportsPadrao() {
  try {
    const p = JSON.parse(fs.readFileSync(path.join(process.cwd(), '.gwm', 'projeto.json'), 'utf8'));
    if (Array.isArray(p.viewports) && p.viewports.length) {
      const valores = p.viewports.map(String);
      return (valores.some((v) => /^320x/i.test(v)) ? valores : ['320x720', ...valores]).join(',');
    }
  } catch (e) { /* sem contrato: usa a proposta interna da RSP-001 */ }
  return '320x720,390x844,768x1024,1440x900';
}

const nomeArq = (s) => s.replace(/^\/+|\/+$/g, '').replace(/[^\w.-]+/g, '-') || 'home';

// Mesmos marcadores do gwm.py (texto provisório e termos internos visíveis ao visitante).
export const PROVISORIO = String.raw`lorem ipsum|(?:\bTODO\b(?=\s*(?:[:\[()\]]|$|<|[*/]))|(?://|/\*|<!--)\s*TODO\b)|\bFIXME\b|\bTBD\b|\bXXX\b|depois preenche|\[inserir|inserir aqui|texto aqui|your text here|placeholder text|texto provis[oó]rio`;
const INTERNO = String.raw`decision_id|catalog_id|delegation_contract|\.gwm/|gwm-diretor|gwm-construtor|gwm-revisor|gwm-conteudo-midia|gwm-sistema-visual|God Website Mod|hero premium|se[cç][aã]o de prova social|agente de copy|\b(?:CON|ART|NAR|COM|ORQ|TIP|COR|SUP|CTL|CPY|DEM|MID|CMP|RSP|MOT|ENG|VAL|REV)-\d{3}\b`;

async function rolarAteOFim(page) {
  await page.evaluate(async () => {
    const passo = Math.max(200, Math.floor(window.innerHeight * 0.8));
    let ultimo = -1;
    for (let i = 0; i < 400; i++) {
      window.scrollBy(0, passo);
      await new Promise((r) => setTimeout(r, 120));
      const y = window.scrollY;
      if (y === ultimo) break;
      ultimo = y;
    }
    window.scrollTo(0, 0);
    await new Promise((r) => setTimeout(r, 200));
  });
}

async function esperarImagens(page, limiteMs = 6000) {
  await page.waitForFunction(() => Array.from(document.images).every((i) => i.complete), null, { timeout: limiteMs })
    .catch(() => {});
}

export async function inspecionar(page, seletorSecoes = "header, main > section, footer") {
  return page.evaluate(({ seletorSecoes, PROVISORIO, INTERNO }) => {
    const vw = document.documentElement.clientWidth;
    const descrever = (el) => {
      let s = el.tagName.toLowerCase();
      if (el.id) s += '#' + el.id;
      else if (el.classList.length) s += '.' + Array.from(el.classList).slice(0, 2).join('.');
      return s;
    };
    const visivel = (el) => {
      const st = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      if (st.display === 'none' || ['hidden', 'collapse'].includes(st.visibility) || r.width <= 0 || r.height <= 0) return false;
      for (let p = el; p; p = p.parentElement) {
        if (Number(getComputedStyle(p).opacity) === 0 || getComputedStyle(p).contentVisibility === 'hidden') return false;
      }
      return true;
    };
    // O atributo não é prova: CSS display:flex/grid pode anular [hidden].
    const ocultosVisiveis = Array.from(document.querySelectorAll('[hidden]:not([hidden="until-found"])'))
      .filter(visivel).map(descrever);
    const fora = [];
    for (const el of document.body.querySelectorAll('*')) {
      if (fora.length >= 15) break;
      if (!visivel(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.right > vw + 1 || r.left < -1) {
        let p = el.parentElement, cortado = false;
        while (p && p !== document.body) {
          const ox = getComputedStyle(p).overflowX;
          if (ox === 'hidden' || ox === 'clip' || ox === 'auto' || ox === 'scroll') { cortado = true; break; }
          p = p.parentElement;
        }
        fora.push({ elemento: descrever(el), left: Math.round(r.left), right: Math.round(r.right), dentro_de_overflow: cortado });
      }
    }
    const imagensQuebradas = Array.from(document.images)
      .filter((i) => i.complete && i.naturalWidth === 0 && (i.currentSrc || i.src))
      .map((i) => i.currentSrc || i.src);
    const imagensSemAlt = Array.from(document.images).filter((i) => !i.hasAttribute('alt')).map((i) => i.currentSrc || i.src);
    const ids = new Set(Array.from(document.querySelectorAll('[id]')).map((e) => e.id));
    const nomesAncoras = new Set(Array.from(document.querySelectorAll('a[name]')).map((e) => e.getAttribute('name')));
    const linksVazios = [];
    const ancorasQuebradas = [];
    for (const a of document.querySelectorAll('a')) {
      const h = a.getAttribute('href');
      const rotulo = (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 60);
      if (h === null || h === '' || h === '#' || /^javascript:/i.test(h)) linksVazios.push({ href: h, rotulo });
      else if (h.startsWith('#') && h.length > 1) {
        const alvo = decodeURIComponent(h.slice(1));
        if (!ids.has(alvo) && !nomesAncoras.has(alvo)) ancorasQuebradas.push({ href: h, rotulo });
      }
    }
    const semNome = [];
    for (const b of document.querySelectorAll('button, [role="button"], a[href]')) {
      const nome = (b.innerText || '').trim() || b.getAttribute('aria-label') || b.getAttribute('aria-labelledby') ||
        b.getAttribute('title') || (b.querySelector('img[alt]:not([alt=""])') ? 'img-alt' : '');
      if (!nome && visivel(b)) semNome.push(descrever(b));
    }
    const fontes = [];
    if (document.fonts) for (const f of document.fonts) fontes.push({ familia: f.family.replace(/["']/g, ''), peso: f.weight, estilo: f.style, status: f.status });
    const familias = {};
    for (const sel of ['h1', 'h2', 'h3', 'p', 'a', 'button', 'input', 'li', 'small', 'label']) {
      const el = document.querySelector(sel);
      if (el) familias[sel] = { familia: getComputedStyle(el).fontFamily, peso: getComputedStyle(el).fontWeight, tamanho: getComputedStyle(el).fontSize };
    }
    const texto = document.body.innerText || '';
    const achar = (fonte) => {
      const rx = new RegExp(fonte, 'gi'), out = [];
      let m;
      while ((m = rx.exec(texto)) && out.length < 20) out.push(texto.slice(Math.max(0, m.index - 30), m.index + m[0].length + 30).replace(/\s+/g, ' '));
      return out;
    };
    const titulos = Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6')).map((h) => `${h.tagName} ${(h.innerText || '').trim().slice(0, 90)}`);
    const secoes = Array.from(document.querySelectorAll(seletorSecoes)).filter(visivel).map((el, i) => {
      const r = el.getBoundingClientRect();
      return { indice: i + 1, elemento: descrever(el), y: Math.round(r.top + window.scrollY), altura: Math.round(r.height) };
    });
    return {
      largura_documento: document.documentElement.scrollWidth, largura_viewport: vw,
      overflow_horizontal: document.documentElement.scrollWidth > vw + 1,
      elementos_fora_da_largura: fora, imagens_quebradas: imagensQuebradas, imagens_sem_alt: imagensSemAlt,
      links_vazios: linksVazios, ancoras_quebradas: ancorasQuebradas, controles_sem_nome: semNome,
      fontes_declaradas: fontes, familias_em_uso: familias,
      texto_provisorio: achar(PROVISORIO), termos_internos: achar(INTERNO),
      ocultos_visiveis: ocultosVisiveis,
      titulos, secoes, h1: document.querySelectorAll('h1').length,
      lang: document.documentElement.getAttribute('lang'), titulo_pagina: document.title,
    };
  }, { seletorSecoes, PROVISORIO, INTERNO });
}

// Amostragem por Tab, sem cliques ou submissões. Não prova ciclo de foco de um painel.
export async function inspecionarTeclado(page, passos = 25) {
  const problemas = [];
  for (let n = 1; n <= passos; n++) {
    await page.keyboard.press('Tab');
    const erro = await page.evaluate(() => {
      const el = document.activeElement;
      if (!el || el === document.body || el === document.documentElement) return null;
      const motivos = [];
      if (el.closest('[aria-hidden="true"], [inert], [hidden]:not([hidden="until-found"])')) motivos.push('camada marcada como oculta ou inerte');
      const r = el.getBoundingClientRect();
      const st = getComputedStyle(el);
      if (r.width <= 0 || r.height <= 0 || st.display === 'none' || ['hidden', 'collapse'].includes(st.visibility)) motivos.push('sem caixa visível');
      for (let p = el; p; p = p.parentElement) {
        if (Number(getComputedStyle(p).opacity) === 0 || getComputedStyle(p).contentVisibility === 'hidden') { motivos.push('ancestral invisível'); break; }
      }
      if (r.right <= 0 || r.left >= innerWidth || r.bottom <= 0 || r.top >= innerHeight) motivos.push('fora da tela após Tab');
      return motivos.length ? { elemento: el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''), motivos } : null;
    });
    if (erro) problemas.push({ passo: n, ...erro });
  }
  return { executado: passos > 0, passos, problemas };
}

// Para os testes específicos do site: aguarda o estado renderizado, não o atributo.
// Ex.: await assertRenderedHidden(page.locator('#rodape-sacola')) após concluir o pedido.
export async function assertRenderedHidden(locator, timeout = 3000) {
  await locator.waitFor({ state: 'hidden', timeout });
}

// Seletores CSS reais do projeto. A espera cobre transições; não mova o foco no teste.
// Ex.: await assertLayerFocus(page, { opener: '#abrir', panel: '#painel', initialFocus: '#fechar' });
export async function assertLayerFocus(page, { opener, panel, initialFocus, timeout = 3000 }) {
  await page.locator(opener).click();
  await page.locator(panel).waitFor({ state: 'visible', timeout });
  await page.waitForFunction((s) => document.activeElement === document.querySelector(s), initialFocus, { timeout });
  await page.keyboard.press('Escape');
  await assertRenderedHidden(page.locator(panel), timeout);
  await page.waitForFunction((s) => document.activeElement === document.querySelector(s), opener, { timeout });
}

async function main() {
  const args = lerArgs(process.argv.slice(2));
  if (args.ajuda || (!args.url && !args.dir)) { console.log(AJUDA); process.exit(args.ajuda ? 0 : 2); }
  const pw = await carregarPlaywright();
  const tipo = pw[args.navegador];
  if (!tipo) throw new Error(`Navegador desconhecido: ${args.navegador}`);

  let servidor = null;
  let base = args.url;
  if (args.dir) {
    servidor = await servirPasta(args.dir, args.spa);
    base = `http://127.0.0.1:${servidor.address().port}`;
  }
  base = base.replace(/\/+$/, '');
  const rotas = args.rotas.split(',').map((r) => r.trim()).filter(Boolean).map((r) => (r.startsWith('/') ? r : '/' + r));
  const viewports = (args.viewports || viewportsPadrao()).split(',').map((v) => {
    const [w, h] = v.trim().toLowerCase().split('x').map(Number);
    if (!w || !h) throw new Error(`Viewport inválido: ${v}`);
    return { width: w, height: h };
  });
  const carimbo = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
  const saida = path.resolve(args.saida || path.join('.gwm', 'evidencias', `captura-${carimbo}`));
  fs.mkdirSync(saida, { recursive: true });
  const seletor = args.secoes || 'header, main > section, main > article, body > section, footer';

  const opcoesLancamento = { headless: true };
  if (args.canal) opcoesLancamento.channel = args.canal;
  if (args.executavel) opcoesLancamento.executablePath = args.executavel;
  let navegador;
  try {
    navegador = await tipo.launch(opcoesLancamento);
  } catch (e) {
    if (!args.canal && !args.executavel && args.navegador === 'chromium') {
      try { navegador = await tipo.launch({ headless: true, channel: 'chrome' }); } catch (e2) { /* segue para o erro */ }
    }
    if (!navegador) {
      console.error('Não foi possível abrir o navegador: ' + e.message.split('\n')[0] +
        '\nRode `npx playwright install chromium` ou use --canal chrome / --executavel <caminho>.');
      process.exit(4);
    }
  }

  const relatorio = {
    ambiente: {
      ferramenta: 'god-website-mode/scripts/capture.mjs', navegador: args.navegador, versao: navegador.version(),
      canal: args.canal || null, plataforma: `${process.platform} ${process.arch}`, node: process.version,
      data: new Date().toISOString(), url_base: args.url || `(pasta servida) ${path.resolve(args.dir)}`,
      viewports: viewports.map((v) => `${v.width}x${v.height}`), escala: 1,
      reduced_motion: !!args.reduced, fontes_bloqueadas: !!args.semFontes, toque: !!args.toque,
      espera_extra_ms: args.esperar, tema: args.tema, tabs_por_rota: args.teclado,
      limites: 'Capturas e Tab não verificam totais, envio, foco ao abrir/fechar nem fluxo de compra. Execute testes específicos.',
    },
    resultados: [],
  };

  for (const vp of viewports) {
    const toque = !!args.toque && vp.width < 1024;
    const contexto = await navegador.newContext({
      viewport: vp, deviceScaleFactor: 1, reducedMotion: args.reduced ? 'reduce' : 'no-preference',
      colorScheme: args.tema, hasTouch: toque, isMobile: toque && args.navegador === 'chromium',
    });
    if (args.semFontes) {
      await contexto.route('**/*', (r) => (r.request().resourceType() === 'font' ? r.abort() : r.continue()));
    }
    for (const rota of rotas) {
      const page = await contexto.newPage();
      const consoleErros = [], falhasRede = [], htmlComoMidia = [];
      page.on('console', (m) => { if (m.type() === 'error') consoleErros.push(m.text().slice(0, 300)); });
      page.on('pageerror', (e) => consoleErros.push('pageerror: ' + String(e.message).slice(0, 300)));
      page.on('requestfailed', (r) => {
        if (!(args.semFontes && r.resourceType() === 'font')) falhasRede.push({ url: r.url(), tipo: r.resourceType(), erro: r.failure()?.errorText });
      });
      page.on('response', (r) => {
        const tipoReq = r.request().resourceType();
        if (r.status() >= 400) falhasRede.push({ url: r.url(), tipo: tipoReq, status: r.status() });
        const ct = (r.headers()['content-type'] || '').toLowerCase();
        if (['image', 'media', 'font'].includes(tipoReq) && ct.includes('text/html')) htmlComoMidia.push(r.url());
      });
      const url = base + rota;
      const inicio = Date.now();
      let status = null;
      try {
        const resp = await page.goto(url, { waitUntil: 'load', timeout: 45000 });
        status = resp ? resp.status() : null;
      } catch (e) {
        relatorio.resultados.push({ rota, viewport: `${vp.width}x${vp.height}`, erro_navegacao: e.message.split('\n')[0] });
        await page.close();
        continue;
      }
      await page.evaluate(() => (document.fonts ? document.fonts.ready : null)).catch(() => {});
      await rolarAteOFim(page);
      await esperarImagens(page);
      await page.waitForTimeout(args.esperar);
      const dados = await inspecionar(page, seletor);
      const prefixo = `${nomeArq(rota)}-${vp.width}x${vp.height}`;
      const capturas = [];
      const completa = path.join(saida, `${prefixo}-completa.png`);
      await page.screenshot({ path: completa, fullPage: true, animations: 'allow' });
      capturas.push(path.relative(process.cwd(), completa));
      if (args.dobra) {
        const dobra = path.join(saida, `${prefixo}-dobra.png`);
        await page.screenshot({ path: dobra, fullPage: false });
        capturas.push(path.relative(process.cwd(), dobra));
      }
      if (args.secoes && !args.semSecoes) {
        const els = await page.$$(seletor);
        let n = 0;
        for (const el of els) {
          const caixa = await el.boundingBox();
          if (!caixa || caixa.height < 2 || caixa.width < 2) continue;
          n += 1;
          const nome = await el.evaluate((e) => (e.id || e.getAttribute('aria-label') || e.tagName).toLowerCase());
          const arq = path.join(saida, `${prefixo}-s${String(n).padStart(2, '0')}-${nomeArq(nome)}.png`);
          try {
            await el.screenshot({ path: arq });
            capturas.push(path.relative(process.cwd(), arq));
          } catch (e) { /* elemento fora de cena ou removido: registrado pela ausência */ }
        }
      }
      const teclado = await inspecionarTeclado(page, args.teclado);
      relatorio.resultados.push({
        teclado, rota, url, status_http: status, viewport: `${vp.width}x${vp.height}`, tempo_ate_captura_ms: Date.now() - inicio,
        capturas, console_erros: consoleErros, falhas_rede: falhasRede, html_servido_como_midia: htmlComoMidia, ...dados,
      });
      await page.close();
    }
    await contexto.close();
  }
  await navegador.close();
  if (servidor) servidor.close();

  const arqRel = path.join(saida, 'relatorio.json');
  fs.writeFileSync(arqRel, JSON.stringify(relatorio, null, 2) + '\n');

  let problemas = 0;
  console.log(`Ambiente: ${relatorio.ambiente.navegador} ${relatorio.ambiente.versao} · ${relatorio.ambiente.plataforma}` +
    `${args.reduced ? ' · reduced-motion' : ''}${args.semFontes ? ' · fontes bloqueadas' : ''}${args.toque ? ' · toque' : ''}`);
  for (const r of relatorio.resultados) {
    if (r.erro_navegacao) { problemas++; console.log(`✗ ${r.rota} @ ${r.viewport}: ${r.erro_navegacao}`); continue; }
    const binarios = new Set(['HTTP ' + r.status_http, 'overflow horizontal', 'h1 ≠ 1']);
    const itens = [
      ['HTTP ' + r.status_http, r.status_http && r.status_http >= 400 ? 1 : 0],
      ['overflow horizontal', r.overflow_horizontal ? 1 : 0],
      ['imagens quebradas', r.imagens_quebradas.length], ['HTML servido como mídia', r.html_servido_como_midia.length],
      ['falhas de rede', r.falhas_rede.length], ['erros de console', r.console_erros.length],
      ['links vazios', r.links_vazios.length], ['âncoras quebradas', r.ancoras_quebradas.length],
      ['controles sem nome', r.controles_sem_nome.length], ['imagens sem alt', r.imagens_sem_alt.length],
      ['texto provisório visível', r.texto_provisorio.length], ['termos internos visíveis', r.termos_internos.length],
      ['h1 ≠ 1', r.h1 === 1 ? 0 : 1],
      ['elementos hidden visíveis', r.ocultos_visiveis.length],
      ['foco oculto no Tab', r.teclado.problemas.length],
    ];
    const ruins = itens.filter(([, n]) => n);
    problemas += ruins.length;
    const fontesErro = r.fontes_declaradas.filter((f) => f.status === 'error').length;
    console.log(`${ruins.length ? '✗' : '✓'} ${r.rota} @ ${r.viewport} · ${r.capturas.length} capturas · ` +
      `fontes: ${r.fontes_declaradas.filter((f) => f.status === 'loaded').length} carregadas, ${fontesErro} com erro` +
      (ruins.length ? ' · ' + ruins.map(([k, n]) => (binarios.has(k) ? k : `${k}: ${n}`)).join(' · ') : ''));
  }
  console.log(`Relatório: ${path.relative(process.cwd(), arqRel)}`);
  console.log('Abra e inspecione as capturas: o relatório não aprova composição nem fluxos (diretiva, regra 7).');
  process.exit(args.estrito && problemas ? 1 : 0);
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch((e) => { console.error(e.stack || String(e)); process.exit(1); });
}
