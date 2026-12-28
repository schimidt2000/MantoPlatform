/**
 * Verify da 385b — nada do que se digita ou procura fica atrás do teclado do celular.
 *
 * Só front-end, sem banco: sobe o Vite do interno, abre no Chromium em tela de iPhone (390×844,
 * toque) e SIMULA o teclado do iOS, que nenhum navegador de computador tem: com um campo em foco o
 * `visualViewport` encolhe 336 px e a janela continua do mesmo tamanho. A API é respondida aqui.
 *
 * Cada cenário roda duas vezes: com a correção e com ela muda (o `visualViewport` não conta que o
 * teclado abriu, que é como o sistema se comportava). Na segunda, os cenários TÊM de falhar.
 *
 * Uso (da raiz): node specs/385b-teclado-no-celular/verify_385b.mjs [--fotos <pasta>]
 */
import { createRequire } from "node:module";
import { mkdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const INTERNAL = join(RAIZ, "frontend/apps/internal");
const TEMP = join(INTERNAL, "verify385b-tmp");
const require = createRequire(join(RAIZ, "frontend/package.json"));
const { chromium } = require("playwright");
const { createServer } = await import(
  pathToFileURL(join(RAIZ, "frontend/node_modules/vite/dist/node/index.js")).href
);
const iFotos = process.argv.indexOf("--fotos");
const FOTOS = iFotos > 0 ? resolve(process.argv[iFotos + 1]) : null;
if (FOTOS) mkdirSync(FOTOS, { recursive: true });

const ALTURA = 844;
const TECLADO = 336;

const USUARIO = {
  id: 1, name: "Pessoa Teste", email: "x@x", roles: ["SUPERADMIN"], is_superadmin: true,
  is_real_superadmin: true, impersonating: null, is_educamanto_responsavel: false,
  conversas_ligadas: false, bate_ponto: false, pode_gerir_rh: false,
};
const CLIENTES = Array.from({ length: 12 }, (_, i) => ({ id: i + 1, name: `Cliente ${i + 1}`, phone: "11999990000" }));
const BUSCA = {
  q: "cliente", minimo: 2, tipos: ["clientes"],
  grupos: [{ tipo: "clientes", rotulo: "Clientes", melhor: 1, total: CLIENTES.length, ver_todos: null,
    itens: CLIENTES.map((c) => ({ tipo: "clientes", id: c.id, titulo: c.name, contexto: "", quando: null, numero: null,
      selos: [], miniatura: { forma: "icone", url: null }, motivo: null, href: `/clientes/${c.id}`, qualidade: 1 })) }],
};

// Peças reais do sistema numa página de bancada, nas posições em que o teclado atrapalha.
const BANCADA = `
import { useState } from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { CheckboxList, Combobox, Dialog, DialogContent, DialogTitle, FilterDropdown, Input, instalarTeclado } from "@manto/ui";
import { ClientPicker } from "../src/components/ClientPicker";
import { Modal } from "../src/components/Modal";
import "../src/index.css";
instalarTeclado();
const opcoes = Array.from({ length: 25 }, (_, i) => ({ value: String(i), label: "Opção " + i }));
const caso = new URLSearchParams(location.search).get("caso");
function Caso() {
  const [v, setV] = useState<string | null>(null);
  const combo = <Combobox aria-label="campo" options={opcoes} value={v} onChange={setV} />;
  if (caso === "combo") return <div style={{ paddingTop: 430, height: 1600 }}>{combo}</div>;
  if (caso === "campo") return <div style={{ paddingTop: 700, height: 1600 }}><Input aria-label="campo" /></div>;
  if (caso === "filtro") return <div style={{ paddingTop: 200, height: 1600 }}><FilterDropdown label="Filtro" count={0}>
    <CheckboxList searchable searchPlaceholder="campo" options={opcoes} selected={[]} onToggle={() => {}} /></FilterDropdown></div>;
  if (caso === "modal") return <Modal open onClose={() => {}} title="Modal"><div style={{ height: 260 }} />
    <ClientPicker value={[]} onChange={() => {}} relationOptions={["Contratante"]} /><div style={{ height: 300 }} /></Modal>;
  if (caso === "tela") return <div className="teclado-tela flex h-[calc(100dvh-3.5rem)] min-h-[420px] flex-col">
    <header>topo</header><div className="min-h-0 flex-1 overflow-y-auto" /><textarea aria-label="campo" /></div>;
  return <Dialog open><DialogContent open className="max-h-[85vh]" aria-describedby={undefined}><DialogTitle>Diálogo</DialogTitle>
    <Input aria-label="campo" /><div style={{ height: 700 }} />{combo2()}<button id="fim">Confirmar</button></DialogContent></Dialog>;
  function combo2() { return caso === "dialogo-combo" ? <Combobox aria-label="combo" options={opcoes} value={v} onChange={setV} /> : null; }
}
createRoot(document.getElementById("root")!).render(<QueryClientProvider client={new QueryClient()}><Caso /></QueryClientProvider>);
`;

/** Roda na página: o teclado do iOS de mentira. `mudo` = o sistema não fica sabendo dele. */
function tecladoFalso({ altura, teclado, mudo }) {
  const vv = new EventTarget();
  let aberto = false;
  let topo = 0;
  Object.defineProperties(vv, {
    height: { get: () => window.innerHeight - (aberto && !mudo ? teclado : 0) },
    width: { get: () => window.innerWidth },
    offsetTop: { get: () => (mudo ? 0 : topo) },
    offsetLeft: { get: () => 0 },
    scale: { get: () => 1 },
  });
  Object.defineProperty(window, "visualViewport", { get: () => vv, configurable: true });
  const digita = (el) => el && (el.tagName === "TEXTAREA" || (el.tagName === "INPUT" && !["checkbox", "radio"].includes(el.type)));
  const atualizar = () => setTimeout(() => {
    const novo = Boolean(digita(document.activeElement));
    if (novo === aberto) return;
    aberto = novo;
    if (!aberto) topo = 0;
    vv.dispatchEvent(new Event("resize"));
    let t = document.getElementById("teclado-falso");
    if (!t) {
      t = document.createElement("div");
      t.id = "teclado-falso";
      t.textContent = "teclado";
      t.style.cssText = `position:fixed;left:0;right:0;top:${altura - teclado}px;height:${teclado}px;background:#c9ccd3;color:#555;z-index:9999;display:flex;align-items:center;justify-content:center;font:16px sans-serif;pointer-events:none`;
      document.documentElement.appendChild(t);
    }
    t.style.visibility = aberto ? "visible" : "hidden";
  }, 40);
  document.addEventListener("focusin", atualizar);
  document.addEventListener("focusout", atualizar);
  window.__empurrar = (px) => { topo = px; vv.dispatchEvent(new Event("scroll")); };
}

rmSync(TEMP, { recursive: true, force: true });
mkdirSync(TEMP);
writeFileSync(join(TEMP, "bancada.tsx"), BANCADA);
writeFileSync(join(TEMP, "index.html"), '<!doctype html><html lang="pt-BR"><head><meta name="viewport" content="width=device-width, initial-scale=1"></head><body><div id="root"></div><script type="module" src="./bancada.tsx"></script></body></html>');

let servidor;
let navegador;
let falhas = 0;
const linha = (ok, texto) => {
  if (!ok) falhas += 1;
  console.log(`${ok ? "PASSOU" : "FALHOU"}  ${texto}`);
};

try {
  servidor = await createServer({
    root: INTERNAL, configFile: join(INTERNAL, "vite.config.ts"), logLevel: "error",
    server: { port: 5385, strictPort: true, host: "127.0.0.1", proxy: {}, hmr: false },
  });
  // O Tailwind lê a config pela pasta corrente.
  process.chdir(INTERNAL);
  await servidor.listen();
  const URL_BASE = "http://127.0.0.1:5385";
  navegador = await chromium.launch();

  const abrir = async (caminho, { mudo = false, toque = true, largura = 390 } = {}) => {
    const contexto = await navegador.newContext({
      viewport: { width: largura, height: ALTURA }, hasTouch: toque, isMobile: toque,
      deviceScaleFactor: 2, reducedMotion: "reduce",
    });
    await contexto.addInitScript(tecladoFalso, { altura: ALTURA, teclado: TECLADO, mudo });
    const pagina = await contexto.newPage();
    pagina.erros = [];
    pagina.on("pageerror", (e) => pagina.erros.push(e.message));
    await pagina.route(/127\.0\.0\.1:5385\/api\//, (rota) => {
      const url = rota.request().url();
      if (url.includes("/api/auth/me")) return rota.fulfill({ json: USUARIO });
      if (url.includes("/api/busca")) return rota.fulfill({ json: BUSCA });
      if (url.includes("/api/clientes/search")) return rota.fulfill({ json: CLIENTES });
      return rota.fulfill({ status: 503, json: { error: { message: "fora do verify" } } });
    });
    await pagina.goto(URL_BASE + caminho);
    return pagina;
  };
  const bancada = (caso, op) => abrir(`/verify385b-tmp/index.html?caso=${caso}`, op);
  const assentar = (p) => p.waitForTimeout(600);
  /** O elemento está inteiro na área livre (acima do teclado)? */
  const livre = async (alvo) => {
    const c = await alvo.boundingBox();
    return Boolean(c) && c.y >= -1 && c.y + c.height <= ALTURA - TECLADO + 1;
  };
  const foto = async (p, nome, mudo) => {
    if (FOTOS) await p.screenshot({ path: join(FOTOS, `${nome}-${mudo ? "antes" : "depois"}.png`) });
  };

  const buscar = async (mudo) => {
    const p = await abrir("/rota-inexistente", { mudo });
    await p.getByRole("button", { name: "Buscar", exact: true }).tap();
    const camada = p.getByRole("dialog", { name: "Buscar no sistema" });
    const campo = camada.getByRole("combobox");
    await campo.fill("cliente");
    await camada.getByRole("option", { name: /Cliente 1/ }).first().waitFor();
    await assentar(p);
    return { p, camada, campo };
  };

  const CENARIOS = {
    // A 395 tirou o campo da folha "Mais": quem procura, no celular, procura pela busca geral.
    "Buscar: dá para rolar até o último resultado": async (mudo) => {
      const { p, camada, campo } = await buscar(mudo);
      await camada.getByRole("listbox").evaluate((l) => {
        for (let n = l; n; n = n.parentElement) n.scrollTo?.(0, n.scrollHeight);
      });
      await foto(p, "buscar", mudo);
      return (await livre(campo)) && (await livre(camada.getByRole("option").last()));
    },
    "Diálogo com altura própria: o botão do fim aparece": async (mudo) => {
      const p = await bancada("dialogo", { mudo });
      await p.getByLabel("campo").tap();
      await assentar(p);
      await p.getByRole("dialog").evaluate((d) => d.scrollTo(0, d.scrollHeight));
      return livre(p.locator("#fim"));
    },
    "Lista de opções no meio da página cabe acima do teclado": async (mudo) => {
      const p = await bancada("combo", { mudo });
      await p.getByLabel("campo").tap();
      await assentar(p);
      await foto(p, "combo", mudo);
      return livre(p.getByRole("listbox"));
    },
    "Lista de opções no fim de um diálogo": async (mudo) => {
      const p = await bancada("dialogo-combo", { mudo });
      await p.getByLabel("combo").tap();
      await assentar(p);
      return (await livre(p.getByLabel("combo"))) && (await livre(p.getByRole("listbox")));
    },
    "Busca de cliente dentro de uma janela": async (mudo) => {
      const p = await bancada("modal", { mudo });
      const campo = p.getByLabel("Buscar cliente");
      await campo.tap();
      await campo.fill("cli");
      await p.getByText("Cliente 1", { exact: true }).waitFor();
      await assentar(p);
      await foto(p, "cliente", mudo);
      return (await livre(campo)) && (await livre(campo.locator("xpath=following-sibling::ul")));
    },
    "Filtro com busca interna cabe acima do teclado": async (mudo) => {
      const p = await bancada("filtro", { mudo });
      await p.getByRole("button", { name: "Filtro" }).tap();
      await p.getByPlaceholder("campo").tap();
      await assentar(p);
      return livre(p.getByRole("dialog"));
    },
    "Campo coberto é trazido para a área livre": async (mudo) => {
      const p = await bancada("campo", { mudo });
      // Foco sem toque: o Playwright rolaria a página antes de tocar.
      await p.getByLabel("campo").evaluate((c) => c.focus({ preventScroll: true }));
      await assentar(p);
      return livre(p.getByLabel("campo"));
    },
    "Tela de conversa: topo e campo juntos": async (mudo) => {
      const p = await bancada("tela", { mudo });
      await p.getByLabel("campo").evaluate((c) => c.focus({ preventScroll: true }));
      await assentar(p);
      return (await livre(p.locator("header"))) && (await livre(p.getByLabel("campo")));
    },
  };
  for (const [nome, cenario] of Object.entries(CENARIOS)) {
    linha(await cenario(false), nome);
    linha(!(await cenario(true)), `  sem a correção, o mesmo cenário falha`);
  }

  {
    const { p, camada, campo } = await buscar(false);
    await foto(p, "buscar-digitando", false);
    linha((await livre(campo)) && (await livre(camada.getByRole("option").first())),
      "Buscar: o campo e o primeiro resultado ficam à vista ao digitar");
    await p.context().close();
  }
  {
    const p = await abrir("/rota-inexistente");
    await p.getByRole("button", { name: "Buscar", exact: true }).tap();
    await assentar(p);
    await p.evaluate(() => window.__empurrar(120));
    await assentar(p);
    const caixa = await p.getByRole("dialog", { name: "Buscar no sistema" }).boundingBox();
    linha(caixa.y === 120 && caixa.height === ALTURA - TECLADO, "a busca acompanha quando o iPhone empurra a tela");
    const letra = await p.locator("[aria-label='Buscar no sistema'] input").evaluate((c) => getComputedStyle(c).fontSize);
    linha(letra === "16px", `campo com 16px no toque, sem zoom do iPhone (${letra})`);
    linha(!(await p.getByRole("navigation", { name: "Navegação principal" }).isVisible().catch(() => false)) ||
      (await p.locator("nav[aria-label='Navegação principal']").getAttribute("aria-hidden")) === "true",
      "a barra de ícones sai com o teclado aberto");
    await p.getByRole("button", { name: "Fechar busca" }).tap();
    await p.evaluate(() => document.activeElement?.blur());
    await assentar(p);
    const resto = await p.evaluate(() => [document.documentElement.dataset.teclado, document.documentElement.style.getPropertyValue("--area-visivel")]);
    linha(!resto[0] && !resto[1], "fechou o teclado, tudo volta ao normal");
    linha((await p.locator("nav[aria-label='Navegação principal']").getAttribute("aria-hidden")) === null, "a barra de ícones volta");
    linha(p.erros.length === 0, `sem erro de JavaScript ${p.erros.join(" | ")}`);
  }
  {
    const p = await bancada("combo", { toque: false, largura: 1280 });
    await p.getByLabel("campo").click();
    await assentar(p);
    const r = await p.evaluate(() => {
      const l = document.querySelector("[role=listbox]");
      return [document.documentElement.dataset.teclado ?? null, l.style.maxHeight, getComputedStyle(document.querySelector("input")).fontSize];
    });
    linha(r[0] === null && r[1] === "" && r[2] === "14px", `computador não muda (${r})`);
  }
} finally {
  await navegador?.close();
  await servidor?.close();
  process.chdir(RAIZ);
  rmSync(TEMP, { recursive: true, force: true });
}
console.log(falhas ? `\n${falhas} FALHA(S)` : "\nTUDO PASSOU");
process.exit(falhas ? 1 : 0);
