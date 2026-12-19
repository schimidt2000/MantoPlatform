import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type KeyboardEvent as ReactKeyboardEvent,
  type ReactNode,
} from "react";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { ChevronDown, Menu, X } from "lucide-react";
import { cn } from "../lib/cn";
import { estaComoAppInstalado } from "../lib/app-instalado";
import { useTecladoAberto } from "../lib/use-teclado-aberto";
import { BarraInferior, type ItemDaBarra } from "./barra-inferior";
import { FolhaDeBaixo } from "./folha-de-baixo";

/** Item de navegação do shell — `active` é calculado pelo app (o pacote não conhece o router). */
export interface NavItemData {
  key: string;
  label: string;
  href: string;
  icon?: ReactNode;
  active?: boolean;
  /** Abre em nova aba (ex.: catálogo público). */
  external?: boolean;
  /** Dica extra exibida via `title`. */
  hint?: string;
}

/** Grupo setorial de itens (Casting, Produção, Comercial…). Sem `label` = grupo do topo. */
export interface NavSectionData {
  label?: string;
  items: NavItemData[];
  /**
   * O grupo recolhe ao clique no rótulo (feature 367). Só vale com `label` e quando o app liga a
   * lembrança (`collapseStorageKey`).
   */
  collapsible?: boolean;
}

interface RenderLinkArgs {
  item: NavItemData;
  className: string;
  children: ReactNode;
  /** Deve ser chamado ao navegar — fecha o drawer no mobile. */
  onNavigate: () => void;
}

export interface AppLayoutProps {
  /** Bloco de marca no topo da sidebar (logo/nome). */
  brand: ReactNode;
  sections: NavSectionData[];
  /** Rodapé da sidebar (usuário, "Ver como", sair). */
  footer?: ReactNode;
  /**
   * Render prop para itens internos — o app injeta seu componente de rota
   * (ex.: `NavLink` do react-router). Itens `external` são renderizados pelo
   * próprio layout como `<a target="_blank">`.
   */
  renderLink: (args: RenderLinkArgs) => ReactNode;
  /** Título mostrado na barra superior do mobile. */
  mobileTitle?: string;
  /**
   * Ações sempre visíveis do shell (feature 272: o sino de notificações). Renderizadas DUAS vezes
   * — na linha da marca da sidebar do desktop e à direita da barra superior do mobile, fora do
   * drawer (um sino escondido atrás do hambúrguer não avisa nada). Só uma instância é visível por
   * vez (`hidden lg:block` × `lg:hidden`); o app é quem garante que as duas leem o mesmo dado.
   */
  headerActions?: ReactNode;
  /**
   * Liga os grupos recolhíveis e diz onde lembrar quais estão recolhidos (chave do `localStorage`;
   * o app põe o id da pessoa nela). Sem a prop, nenhum grupo recolhe.
   */
  collapseStorageKey?: string;
  /**
   * Espaço fixo acima dos grupos, fora da rolagem (feature 367: o atalho da Agenda e o botão "Novo
   * evento"; feature 395: o botão que abre a busca geral). Recebe o `onNavigate` que fecha a gaveta
   * do celular e o `abrirBusca` da camada "Buscar". Desenhado duas vezes, como o rodapé: o app
   * guarda o estado fora daqui.
   */
  navHeader?: (onNavigate: () => void, abrirBusca: () => void) => ReactNode;
  /**
   * Feature 395: o conteúdo da busca geral. Com a prop, a camada "Buscar" desenha isto no lugar do
   * menu e passa a existir também no computador (painel no centro, aberto por Ctrl+K ou pelo
   * `abrirBusca` do `navHeader`). O conteúdo fica SEMPRE montado e precisa ter um `<input>`: é nele
   * que o foco cai dentro do toque (o iOS só abre o teclado assim). Sem a prop, a camada segue como
   * na 385: o `navHeader` e o menu em tela cheia, só no celular.
   */
  busca?: (acoes: { aberta: boolean; fechar: () => void }) => ReactNode;
  /**
   * Feature 385: os itens da barra de ícones do celular. Com eles, abaixo de `lg` somem o ☰ e a
   * gaveta lateral; o conteúdo da gaveta passa a abrir numa folha de baixo ("Mais") e a busca
   * ganha uma camada de tela cheia ("Buscar", ver `busca`). Sem a prop, tudo como antes.
   */
  barraInferior?: (acoes: { abrirMais: () => void; abrirBusca: () => void }) => ItemDaBarra[];
  /** Chamado quando a folha, a busca ou a gaveta fecham (o app limpa o texto da busca). */
  onMenuFechado?: () => void;
  children: ReactNode;
}

/** Lê a lista de grupos recolhidos. Armazenamento bloqueado ou lixo = nenhum recolhido. */
function lerRecolhidos(chave: string | undefined): string[] {
  if (!chave) return [];
  try {
    const bruto = window.localStorage.getItem(chave);
    const lista: unknown = bruto ? JSON.parse(bruto) : [];
    return Array.isArray(lista) ? lista.filter((v): v is string => typeof v === "string") : [];
  } catch {
    // Aba anônima ou armazenamento bloqueado: o menu funciona com tudo aberto.
    return [];
  }
}

function gravarRecolhidos(chave: string, recolhidos: string[]): void {
  try {
    window.localStorage.setItem(chave, JSON.stringify(recolhidos));
  } catch {
    // Sem armazenamento a escolha vale só até recarregar; não é erro para a pessoa.
  }
}

const NAV_ITEM_CLASS =
  "flex items-center gap-2.5 rounded-md px-3 py-2 text-sm font-medium transition-colors";
// Os brancos daqui são LEGÍTIMOS nos dois temas e não devem virar `on-color`: a sidebar é
// escura no claro (#1f1a30) e no escuro (#2a2438), então o branco dá 14.92:1 e 13.4:1. Trocar
// por um token que inverte deixaria a coluna com texto preto sobre roxo escuro.
const NAV_ITEM_IDLE = "text-white/65 hover:bg-white/5 hover:text-white";
const NAV_ITEM_ACTIVE = "bg-white/10 text-white";

function navItemClass(active: boolean | undefined): string {
  return cn(NAV_ITEM_CLASS, active ? NAV_ITEM_ACTIVE : NAV_ITEM_IDLE);
}

function NavItemContent({ item }: { item: NavItemData }) {
  return (
    <>
      {item.icon && (
        <span aria-hidden className="flex h-4 w-4 shrink-0 items-center justify-center [&>svg]:h-4 [&>svg]:w-4">
          {item.icon}
        </span>
      )}
      <span className="truncate">{item.label}</span>
    </>
  );
}

// white/35 sobre a sidebar #1f1a30 dava 3.19:1 a 11px — reprovava AA. white/60 dá 6.75:1; o
// `uppercase`/`tracking-wider` já entrega a discrição que a opacidade baixa buscava, e a
// hierarquia se mantém pelo branco puro dos itens.
const SECTION_LABEL_CLASS =
  "px-3 pb-1 pt-2 text-[11px] font-semibold uppercase tracking-wider text-white/60";

function SidebarNav({
  sections,
  renderLink,
  onNavigate,
  recolhidos,
  onAlternar,
}: Pick<AppLayoutProps, "sections" | "renderLink"> & {
  onNavigate: () => void;
  /** `null` = grupos não recolhem (o app não ligou a lembrança). */
  recolhidos: string[] | null;
  onAlternar: (label: string) => void;
}) {
  // O modo da janela não muda com ela aberta: lê uma vez.
  const [comoApp] = useState(estaComoAppInstalado);
  return (
    <nav className="flex-1 space-y-4 overflow-y-auto px-3 py-4">
      {sections.map((section, index) => {
        // O grupo da página aberta nunca aparece fechado (senão o item marcado some e a pessoa
        // perde onde está). Por isso ele nem vira botão: um rótulo que recebe o clique e não
        // recolhe seria botão morto.
        const temAtivo = section.items.some((item) => item.active);
        const recolhe = Boolean(
          section.label && section.collapsible && recolhidos && !temAtivo,
        );
        const aberto = !recolhe || !(recolhidos ?? []).includes(section.label as string);
        return (
        <div key={section.label ?? `top-${index}`} className="space-y-0.5">
          {section.label &&
            (recolhe ? (
              <button
                type="button"
                onClick={() => onAlternar(section.label as string)}
                aria-expanded={aberto}
                className={cn(
                  SECTION_LABEL_CLASS,
                  "flex w-full items-center justify-between rounded-md text-left hover:text-white focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/40",
                )}
              >
                {section.label}
                <ChevronDown
                  aria-hidden
                  className={cn("h-3.5 w-3.5 transition-transform", aberto ? "" : "-rotate-90")}
                />
              </button>
            ) : (
              <div className={SECTION_LABEL_CLASS}>{section.label}</div>
            ))}
          {aberto && section.items.map((item) =>
            item.external ? (
              // No app instalado (iPhone pela Tela de Início) "outra aba" vira uma janela sem saída:
              // abre na mesma janela, e o catálogo mostra "← Voltar ao sistema" (feature 320).
              <a
                key={item.key}
                href={item.href}
                target={comoApp ? undefined : "_blank"}
                rel="noopener"
                title={comoApp ? undefined : item.hint}
                className={navItemClass(item.active)}
              >
                <NavItemContent item={item} />
              </a>
            ) : (
              <span key={item.key} className="block" title={item.hint}>
                {renderLink({
                  item,
                  className: navItemClass(item.active),
                  children: <NavItemContent item={item} />,
                  onNavigate,
                })}
              </span>
            ),
          )}
        </div>
        );
      })}
    </nav>
  );
}

/**
 * Shell institucional da Plataforma Manto (feature 173): sidebar fixa roxa escura no
 * desktop, drawer retrátil no mobile, navegação agrupada por setor e rodapé com o
 * usuário/"Ver como". Transições via framer-motion respeitando `prefers-reduced-motion`.
 */
function AppLayout({
  brand,
  sections,
  footer,
  renderLink,
  mobileTitle = "Manto",
  headerActions,
  collapseStorageKey,
  navHeader,
  busca,
  barraInferior,
  onMenuFechado,
  children,
}: AppLayoutProps) {
  const [drawerOpen, setDrawerOpen] = useState(false);
  // Feature 385: "Mais" (folha de baixo) e "Buscar" (tela cheia), só abaixo de `lg`.
  const [maisAberto, setMaisAberto] = useState(false);
  const [buscaAberta, setBuscaAberta] = useState(false);
  const camadaDaBusca = useRef<HTMLDivElement>(null);
  // Quem tinha o foco quando a busca abriu (o botão da barra, o da lateral): é para onde ele volta.
  const voltarFoco = useRef<HTMLElement | null>(null);
  const temBusca = Boolean(busca);
  const tecladoAberto = useTecladoAberto();
  const reduceMotion = useReducedMotion();
  const menuAberto = drawerOpen || maisAberto || buscaAberta;
  // Um "fechar" para as três formas de menu do celular: escolher uma tela fecha qualquer uma.
  const closeDrawer = useCallback(() => {
    setDrawerOpen(false);
    setMaisAberto(false);
    setBuscaAberta(false);
    voltarFoco.current?.focus({ preventScroll: true });
    voltarFoco.current = null;
    onMenuFechado?.();
  }, [onMenuFechado]);
  const abrirMais = useCallback(() => setMaisAberto(true), []);
  // O foco vai ao campo AQUI, dentro do toque: o iOS só abre o teclado com foco dado no próprio
  // gesto, e um efeito depois da renderização já seria tarde. Por isso a camada fica montada
  // (inerte e transparente) e só se revela.
  const abrirBusca = useCallback(() => {
    const camada = camadaDaBusca.current;
    if (!camada) return;
    const comFoco = document.activeElement;
    if (comFoco instanceof HTMLElement && !camada.contains(comFoco)) voltarFoco.current = comFoco;
    camada.removeAttribute("inert");
    const campo = camada.querySelector<HTMLInputElement>("input");
    campo?.focus();
    campo?.select();
    setBuscaAberta(true);
  }, []);

  // Ctrl+K / ⌘K abre a busca geral de qualquer tela (feature 395).
  useEffect(() => {
    if (!temBusca) return;
    const aoTeclar = (event: KeyboardEvent) => {
      if (!(event.ctrlKey || event.metaKey) || event.altKey || event.key.toLowerCase() !== "k") return;
      event.preventDefault();
      abrirBusca();
    };
    window.addEventListener("keydown", aoTeclar);
    return () => window.removeEventListener("keydown", aoTeclar);
  }, [temBusca, abrirBusca]);

  // No iPhone o teclado cobre o pé da tela sem encolher a página. A camada da busca acompanha a
  // área visível, para o último resultado não ficar atrás do teclado.
  useEffect(() => {
    const camada = camadaDaBusca.current;
    const vv = window.visualViewport;
    if (!buscaAberta || !camada || !vv) return;
    const ajustar = () => {
      camada.style.height = `${vv.height}px`;
      camada.style.top = `${vv.offsetTop}px`;
    };
    ajustar();
    vv.addEventListener("resize", ajustar);
    vv.addEventListener("scroll", ajustar);
    return () => {
      vv.removeEventListener("resize", ajustar);
      vv.removeEventListener("scroll", ajustar);
      camada.style.height = "";
      camada.style.top = "";
    };
  }, [buscaAberta]);

  // A busca é um diálogo: o Tab dá a volta dentro dela em vez de ir para a página de trás.
  const prenderTab = (event: ReactKeyboardEvent<HTMLDivElement>) => {
    if (event.key !== "Tab") return;
    const focaveis = Array.from(
      event.currentTarget.querySelectorAll<HTMLElement>(
        'a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])',
      ),
    ).filter((el) => el.offsetParent !== null);
    if (focaveis.length === 0) return;
    const primeiro = focaveis[0];
    const ultimo = focaveis[focaveis.length - 1];
    if (event.shiftKey && document.activeElement === primeiro) {
      event.preventDefault();
      ultimo.focus();
    } else if (!event.shiftKey && document.activeElement === ultimo) {
      event.preventDefault();
      primeiro.focus();
    }
  };

  // Grupos recolhidos: um estado só para a sidebar e a gaveta. A chave muda quando outra pessoa
  // entra no mesmo navegador, então relê.
  const [recolhidos, setRecolhidos] = useState<string[]>(() => lerRecolhidos(collapseStorageKey));
  useEffect(() => {
    setRecolhidos(lerRecolhidos(collapseStorageKey));
  }, [collapseStorageKey]);
  const alternarGrupo = useCallback(
    (label: string) => {
      if (!collapseStorageKey) return;
      setRecolhidos((atual) => {
        const proximo = atual.includes(label)
          ? atual.filter((item) => item !== label)
          : [...atual, label];
        gravarRecolhidos(collapseStorageKey, proximo);
        return proximo;
      });
    },
    [collapseStorageKey],
  );

  // Fecha o drawer com Esc e quando o viewport cresce para desktop (sem overlay órfão). A folha do
  // "Mais" tem o Esc do Radix; a busca e a gaveta dependem deste.
  useEffect(() => {
    if (!menuAberto) return;
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") closeDrawer();
    };
    const desktop = window.matchMedia("(min-width: 1024px)");
    const onChange = () => {
      if (!desktop.matches) return;
      // A gaveta e a folha são só do celular; a busca geral (395) existe nos dois tamanhos.
      if (temBusca) {
        setDrawerOpen(false);
        setMaisAberto(false);
      } else closeDrawer();
    };
    window.addEventListener("keydown", onKeyDown);
    desktop.addEventListener("change", onChange);
    return () => {
      window.removeEventListener("keydown", onKeyDown);
      desktop.removeEventListener("change", onChange);
    };
  }, [menuAberto, closeDrawer, temBusca]);

  // `comAcoes` só na sidebar do desktop: no drawer do mobile as ações já estão na barra superior,
  // e uma terceira cópia dentro do drawer apareceria junto com a da barra.
  const sidebarInner = (comAcoes: boolean) => (
    // `min-h-0 flex-1`: dentro da folha de baixo (altura máxima, sem altura fixa) a lista rola em
    // vez de vazar; na sidebar e na gaveta o `h-full` segue mandando.
    <div className="flex h-full min-h-0 flex-1 flex-col">
      <div className="flex items-center justify-between gap-2 border-b border-white/10 px-5 py-4">
        {brand}
        {comAcoes && headerActions}
      </div>
      {navHeader && (
        <div className="space-y-2 border-b border-white/10 px-3 py-3">{navHeader(closeDrawer, abrirBusca)}</div>
      )}
      <SidebarNav
        sections={sections}
        renderLink={renderLink}
        onNavigate={closeDrawer}
        recolhidos={collapseStorageKey ? recolhidos : null}
        onAlternar={alternarGrupo}
      />
      {footer && <div className="border-t border-white/10 px-3 py-3">{footer}</div>}
    </div>
  );

  const itensDaBarra = barraInferior?.({ abrirMais, abrirBusca });

  // "Buscar". Montada sempre (ver `abrirBusca`), inerte e transparente enquanto fechada. Com a
  // prop `busca` (395) é a busca geral: tela cheia no celular, painel no centro no computador.
  // Sem ela, é a camada da 385: o topo do menu e os grupos em tela cheia, só no celular.
  const camadaBuscar = (
    <div
      ref={camadaDaBusca}
      role="dialog"
      aria-modal={buscaAberta || undefined}
      aria-label="Buscar no sistema"
      aria-hidden={!buscaAberta || undefined}
      {...(buscaAberta ? {} : { inert: "" })}
      onKeyDown={prenderTab}
      // No computador, clicar no véu (fora do painel) fecha.
      onMouseDown={
        busca
          ? (event) => {
              if (event.target !== event.currentTarget) return;
              // Sem isto o clique no véu leva o foco para a página, e ele não volta a quem abriu.
              event.preventDefault();
              closeDrawer();
            }
          : undefined
      }
      className={cn(
        "fixed inset-0 z-50 flex flex-col pt-[env(safe-area-inset-top)] pl-[env(safe-area-inset-left)] pr-[env(safe-area-inset-right)] transition-[opacity,transform]",
        busca
          ? "bg-panel lg:items-center lg:bg-black/45 lg:px-4 lg:pb-6 lg:pt-24"
          : "bg-sidebar-bg lg:hidden",
        reduceMotion ? "duration-0" : "duration-200",
        buscaAberta ? "opacity-100" : "pointer-events-none translate-y-3 opacity-0 lg:translate-y-0",
      )}
    >
      {busca ? (
        <div className="flex min-h-0 w-full flex-1 flex-col bg-panel lg:max-w-2xl lg:flex-initial lg:overflow-hidden lg:rounded-xl lg:border lg:border-line lg:shadow-2xl">
          {busca({ aberta: buscaAberta, fechar: closeDrawer })}
        </div>
      ) : (
        <>
          <div className="flex items-start gap-2 border-b border-white/10 px-3 py-3">
            <div className="min-w-0 flex-1 space-y-2">{navHeader?.(closeDrawer, abrirBusca)}</div>
            <button
              type="button"
              onClick={closeDrawer}
              aria-label="Fechar busca"
              title="Fechar busca"
              className="flex h-11 w-11 shrink-0 items-center justify-center rounded-md text-white/70 hover:bg-white/10 hover:text-white"
            >
              <X className="h-5 w-5" aria-hidden />
            </button>
          </div>
          <SidebarNav
            sections={sections}
            renderLink={renderLink}
            onNavigate={closeDrawer}
            recolhidos={collapseStorageKey ? recolhidos : null}
            onAlternar={alternarGrupo}
          />
        </>
      )}
    </div>
  );


  return (
    <div
      className={cn(
        "min-h-screen bg-bg lg:pl-64",
        // Altura que a barra ocupa no pé da tela. Rodapés fixos das páginas seguem esta variável
        // para ficar acima dela (FR-010); no `lg+` e com o teclado aberto ela vale zero.
        itensDaBarra &&
          (tecladoAberto
            ? "[--barra-inferior:0px]"
            : "[--barra-inferior:calc(4rem+env(safe-area-inset-bottom))] lg:[--barra-inferior:0px]"),
        itensDaBarra && "pl-[env(safe-area-inset-left)] pr-[env(safe-area-inset-right)] lg:pr-0",
      )}
    >
      {/* Sidebar fixa — desktop */}
      {/* A costura da direita só aparece no tema escuro: lá `sidebar-line` é um roxo mais
          claro que separa a coluna do fundo da página (1.27:1 sozinho é sutil demais); no tema
          claro o token vale o próprio `sidebar-bg`, então a borda some — a sidebar escura já
          se destaca sobre a página clara sem ajuda nenhuma. */}
      <aside className="fixed inset-y-0 left-0 z-40 hidden w-64 border-r border-sidebar-line bg-sidebar-bg lg:block">
        {sidebarInner(true)}
      </aside>

      {/* Barra superior — mobile. Com a barra de ícones (385) ela fica mais baixa e sem o ☰, e
          desce o que a barra de status do iPhone ocupa no modo app instalado. */}
      <header
        className={cn(
          "sticky top-0 z-30 flex items-center gap-3 border-b border-line bg-panel px-4 lg:hidden",
          itensDaBarra ? "h-[calc(3rem+env(safe-area-inset-top))] pt-[env(safe-area-inset-top)]" : "h-14",
        )}
      >
        {!itensDaBarra && (
          <button
            type="button"
            onClick={() => setDrawerOpen(true)}
            aria-label="Abrir menu"
            title="Abrir menu"
            className="flex h-11 w-11 items-center justify-center rounded-md text-ink hover:bg-surface-2"
          >
            <Menu className="h-5 w-5" aria-hidden />
          </button>
        )}
        <span className="min-w-0 truncate text-base font-semibold text-ink">{mobileTitle}</span>
        {headerActions && <div className="ml-auto flex shrink-0 items-center">{headerActions}</div>}
      </header>

      {itensDaBarra && (
        <>
          <BarraInferior
            itens={itensDaBarra}
            escondida={tecladoAberto}
            className="lg:hidden"
            renderLink={({ item, className, children }) =>
              renderLink({
                item: { key: item.key, label: item.label, href: item.href ?? "/", active: item.active },
                className,
                children,
                onNavigate: closeDrawer,
              })
            }
          />

          {/* "Mais": o conteúdo da gaveta, numa folha que sobe de baixo. */}
          <FolhaDeBaixo
            aberta={maisAberto}
            onFechar={closeDrawer}
            titulo="Menu"
            className="bg-sidebar-bg lg:hidden"
          >
            {sidebarInner(false)}
          </FolhaDeBaixo>

          {!busca && camadaBuscar}
        </>
      )}
      {busca && camadaBuscar}

      {/* Drawer — mobile */}
      <AnimatePresence>
        {drawerOpen && (
          <>
            <motion.div
              key="overlay"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: reduceMotion ? 0 : 0.2 }}
              onClick={closeDrawer}
              className="fixed inset-0 z-40 bg-black/50 lg:hidden"
              aria-hidden
            />
            <motion.aside
              key="drawer"
              initial={{ x: reduceMotion ? 0 : "-100%" }}
              animate={{ x: 0 }}
              exit={{ x: reduceMotion ? 0 : "-100%", opacity: reduceMotion ? 0 : 1 }}
              transition={{ duration: reduceMotion ? 0 : 0.25, ease: "easeOut" }}
              className="fixed inset-y-0 left-0 z-50 w-72 max-w-[85vw] bg-sidebar-bg lg:hidden"
            >
              <button
                type="button"
                onClick={closeDrawer}
                aria-label="Fechar menu"
                title="Fechar menu"
                className="absolute right-2 top-3 flex h-11 w-11 items-center justify-center rounded-md text-white/70 hover:bg-white/10 hover:text-white"
              >
                <X className="h-5 w-5" aria-hidden />
              </button>
              {sidebarInner(false)}
            </motion.aside>
          </>
        )}
      </AnimatePresence>

      <main className={cn("min-h-screen", itensDaBarra && "pb-[var(--barra-inferior)]")}>{children}</main>
    </div>
  );
}

export { AppLayout };
