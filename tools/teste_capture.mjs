#!/usr/bin/env node
// Testes locais reais em navegador; não dependem de sites externos.
// npm i -D playwright && npx playwright install chromium
// CAPTURE_EXECUTABLE=/usr/bin/chromium node tools/teste_capture.mjs
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { createRequire } from 'node:module';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { lerArgs, PROVISORIO, inspecionar, inspecionarTeclado, assertRenderedHidden, assertLayerFocus } from '../skills/god-website-mode/scripts/capture.mjs';

// Pode rodar somente os testes de unidade quando não há binário do navegador.
for (const texto of ['todo mês', 'TODO MÊS', 'Todo dia', 'TODO O CATÁLOGO', 'Sobretudo para você']) {
  assert.equal(new RegExp(PROVISORIO, 'i').test(texto), false, texto);
}
for (const texto of ['TODO:', '[TODO]', '(TODO)', 'TODO)', 'TODO', 'TODO(cliente)', 'FIXME', 'TBD', 'Lorem ipsum']) {
  assert.equal(new RegExp(PROVISORIO, 'i').test(texto), true, texto);
}
assert.equal(lerArgs([]).teclado, 25);
assert.equal(lerArgs(['--teclado', '0']).teclado, 0);
assert.equal(lerArgs(['--tema', 'dark']).tema, 'dark');
assert.throws(() => lerArgs(['--teclado', '-1']));
assert.throws(() => lerArgs(['--teclado', 'x']));
assert.throws(() => lerArgs(['--tema', 'desconhecido']));
assert.equal(lerArgs(['--secoes', 'main', '--sem-secoes']).semSecoes, true);
if (process.argv.includes('--sem-navegador')) {
  console.log('Unidade OK: marcadores em português e opções CLI. Navegador NÃO executado.');
  process.exit(0);
}

const require = createRequire(import.meta.url);
let pw;
try { pw = require('playwright'); }
catch (e) {
  if (!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) throw e;
  pw = require(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, 'playwright'));
}
const execPath = process.env.CAPTURE_EXECUTABLE;
const launch = execPath ? { executablePath: execPath } : {};
const browser = await pw.chromium.launch({ headless: true, ...launch });
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'gwm-capture-'));
const script = fileURLToPath(new URL('../skills/god-website-mode/scripts/capture.mjs', import.meta.url));

async function capturar(...args) {
  const env = { ...process.env };
  if (env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) env.NODE_PATH = [env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, env.NODE_PATH].filter(Boolean).join(path.delimiter);
  const command = [script, '--dir', tmp, '--saida', path.join(tmp, 'out'), '--esperar', '0', ...args];
  if (execPath) command.push('--executavel', execPath);
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, command, { cwd: tmp, env, stdio: ['ignore', 'pipe', 'pipe'] });
    let output = '';
    child.stdout.on('data', (x) => output += x);
    child.stderr.on('data', (x) => output += x);
    child.on('error', reject);
    child.on('close', (code) => resolve({ code, output, report: fs.existsSync(path.join(tmp, 'out/relatorio.json')) ? JSON.parse(fs.readFileSync(path.join(tmp, 'out/relatorio.json'))) : null }));
  });
}
try {
  const page = await browser.newPage();
  await page.setContent(`<!doctype html><html lang="pt-BR"><title>Clube de café</title>
    <style>#finalizar[hidden]{display:block} #invisivel{opacity:0}</style>
    <h1>Clube de café</h1><p>Receba café todo mês. TODO MÊS. Tudo para toda a família.</p>
    <button id="finalizar" hidden>Finalizar</button><button id="invisivel">Invisível</button>
    <button id="abrir">Abrir produto</button><aside id="painel" hidden><button id="fechar">Fechar</button></aside>
    <script>
      const abrir=document.querySelector('#abrir'), painel=document.querySelector('#painel');
      abrir.onclick=()=>{painel.hidden=false;setTimeout(()=>document.querySelector('#fechar').focus(),80)};
      document.addEventListener('keydown',e=>{if(e.key==='Escape'){painel.hidden=true;abrir.focus()}});
    </script></html>`);
  let result = await inspecionar(page);
  assert.deepEqual(result.texto_provisorio, [], 'texto mensal legítimo deve passar');
  assert.deepEqual(result.ocultos_visiveis, ['button#finalizar'], 'CSS anulando hidden deve ser detectado');
  await assert.rejects(assertRenderedHidden(page.locator('#finalizar'), 150));
  let keyboard = await inspecionarTeclado(page, 6);
  assert(keyboard.problemas.some((p) => p.elemento === 'button#invisivel'), 'Tab em opacity:0 deve falhar');
  assert(keyboard.problemas.some((p) => p.elemento === 'button#finalizar'), 'Tab em camada hidden visível deve falhar');
  await page.addStyleTag({ content: '[hidden]{display:none!important} #invisivel{display:none}' });
  await assertRenderedHidden(page.locator('#finalizar'));
  await assertLayerFocus(page, { opener: '#abrir', panel: '#painel', initialFocus: '#fechar' });
  await page.evaluate(() => document.querySelector('p').textContent = 'TODO: preencher. [TODO] FIXME TBD');
  result = await inspecionar(page);
  assert(result.texto_provisorio.length >= 4, 'marcadores explícitos precisam continuar detectáveis');
  await page.close();

  fs.writeFileSync(path.join(tmp, 'index.html'), '<!doctype html><html lang="pt-BR"><head><title>Café</title><link rel="icon" href="data:,"></head><body><main><section><h1>Café</h1><p>Receba todo mês</p><button>Comprar</button></section></main></body></html>');
  let run = await capturar('--estrito');
  assert.equal(run.code, 0, run.output);
  assert.deepEqual(run.report.ambiente.viewports, ['320x720','390x844','768x1024','1440x900']);
  assert(run.report.resultados.every((r) => r.capturas.length === 1), 'uma captura por viewport no padrão');
  assert(run.report.resultados.every((r) => r.teclado.executado && r.teclado.passos === 25));
  run = await capturar('--viewports', '390x844', '--dobra', '--secoes', 'main > section', '--tema', 'dark', '--teclado', '0', '--estrito');
  assert.equal(run.code, 0, run.output);
  assert.equal(run.report.resultados[0].capturas.length, 3, 'extras são opt-in');
  assert.equal(run.report.ambiente.tema, 'dark');
  assert.equal(run.report.resultados[0].teclado.executado, false);
  run = await capturar('--viewports', '390x844', '--secoes', 'main > section', '--sem-secoes', '--estrito');
  assert.equal(run.code, 0, run.output);
  assert.equal(run.report.resultados[0].capturas.length, 1, '--sem-secoes preservado');
  fs.appendFileSync(path.join(tmp, 'index.html'), '<style>[hidden]{display:block}</style><button hidden>Pedido antigo</button>');
  run = await capturar('--viewports', '390x844', '--estrito');
  assert.equal(run.code, 1, 'modo estrito deve recusar hidden visível');
  assert.equal(run.report.resultados[0].ocultos_visiveis.length, 1);
  console.log('Captura validada: texto português, hidden renderizado, Tab, ciclo de foco, 4 larguras, extras opt-in e modo estrito.');
} finally {
  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
}
