import { useCallback, useEffect, useState, type KeyboardEvent, type ReactNode } from "react";
import { Link, NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import {
  CalendarDays,
  Drama,
  GraduationCap,
  Home,
  LogOut,
  Megaphone,
  Menu,
  Plus,
  Printer,
  Search,
  Shirt,
  UserRound,
  WalletCards,
} from "lucide-react";
import { AppLayout, Skeleton, ThemeSwitch, cn, type ItemDaBarra } from "@manto/ui";
import { InterruptorDaEntradaDireta, OfertasDepoisDoLogin, aoTocarNoAviso } from "@manto/nativo";
import {
  abasDaPagina,
  acaoNovoEvento,
  barraDoCelular,
  buildNavSections,
  buscarNoMenu,
  itemEmDestaque,
  tituloDaPagina,
} from "../lib/navigation";
import {
  isRevendedorOnly,
  useCurrentUser,
  useImpersonate,
  useImpersonateReset,
  useLogout,
} from "../lib/useAuth";
import type { AuthUser } from "../lib/types";
import { AbasDoModulo } from "./AbasDoModulo";
import { FaixaSumidosGoogle } from "./FaixaSumidosGoogle";
import { NotificacoesBell } from "./notificacoes/NotificacoesBell";

/** Papéis simuláveis no "Ver como" — paridade com IMPERSONABLE_ROLES do backend. */
const IMPERSONABLE_ROLES = ["CASTING", "FIGURINO", "COMERCIAL", "FINANCEIRO", "ENSAIO"];

function Brand() {
  return (
    <div className="flex items-center gap-3">
      <div className="flex h-9 w-9 items-center justify-center rounded-md bg-sidebar-accent/15 text-lg font-bold text-sidebar-accent">
        M
      </div>
      <div>
        <div className="text-base font-bold leading-tight text-white">Manto</div>
        {/* white/40 dava 3.79:1 a 11px sobre a sidebar #1f1a30; /60 sobe para 6.75:1. */}
        <div className="text-[11px] uppercase tracking-widest text-white/60">Plataforma</div>
      </div>
    </div>
  );
}

function RoleSwitcher({ user }: { user: AuthUser }) {
  const impersonate = useImpersonate();
  const reset = useImpersonateReset();
  const pending = impersonate.isPending || reset.isPending;

  if (!user.is_real_superadmin) return null;

  return (
    <div className="mb-2 border-b border-white/10 pb-2">
      <div className="px-2 pb-1.5 text-[11px] font-semibold uppercase tracking-wider text-white/60">
        Ver como:
      </div>
      <div className="flex flex-wrap gap-1 px-2">
        {IMPERSONABLE_ROLES.map((role) => {
          const active = user.impersonating === role;
          return (
            <button
              key={role}
              type="button"
              disabled={pending || active}
              onClick={() => impersonate.mutate(role)}
              title={`Ver o sistema como ${role}`}
              className={cn(
                "rounded-full px-2 py-1 text-[10px] font-semibold uppercase tracking-wide transition-colors disabled:opacity-60",
                // Os brancos daqui ficam como estão: a sidebar é escura nos DOIS temas, então
                // `white/60` sobre o chip `white/10` dá 5.63:1 no claro e 5.09:1 no escuro.
                // Trocar por `on-color` (que inverte) deixaria o chip preto sobre roxo escuro.
                active
                  ? "bg-sidebar-accent text-sidebar-bg"
                  : "bg-white/10 text-white/60 hover:bg-white/20 hover:text-white",
              )}
            >
              {role}
            </button>
          );
        })}
        {user.impersonating && (
          <button
            type="button"
            disabled={pending}
            onClick={() => reset.mutate()}
            title="Voltar ao papel real de administrador"
            className="rounded-full border border-sidebar-accent/60 px-2 py-1 text-[10px] font-semibold uppercase tracking-wide text-sidebar-accent transition-colors hover:bg-sidebar-accent/15 disabled:opacity-60"
          >
            {pending ? "…" : "Admin"}
          </button>
        )}
      </div>
    </div>
  );
}

function SidebarFooter({ user }: { user: AuthUser }) {
  const logout = useLogout();
  const navigate = useNavigate();

  return (
    <div className="space-y-2">
      <RoleSwitcher user={user} />
      <div className="flex items-center gap-2.5 rounded-md px-2 py-1.5">
        <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-sidebar-accent/20 text-sm font-semibold text-sidebar-accent">
          {user.name.charAt(0).toUpperCase()}
        </div>
        <div className="min-w-0">
          <div className="truncate text-sm font-medium text-white">{user.name}</div>
          {/* white/45 = 4.41:1 a 11px (reprova AA); /70 sobe para 8.75:1. */}
          <div className="truncate text-[11px] text-white/70">
            {user.impersonating ? (
              <span className="font-semibold text-sidebar-accent">{user.impersonating}</span>
            ) : (
              user.roles.join(", ")
            )}
          </div>
        </div>
      </div>
      {/* Fica no rodapé (e não numa tela de preferências) porque o `AppLayout` renderiza este
          bloco DUAS vezes — sidebar do desktop e drawer do mobile —, então o switch aparece nos
          dois sem nenhuma duplicação de código. As instâncias compartilham estado via `useTheme`,
          que lê a classe do `<html>` em vez de guardar um `useState` por cópia. */}
      <ThemeSwitch />
      {/* Só no aplicativo de celular, num aparelho com biometria (feature 386): liga e desliga a
          entrada pelo rosto ou digital depois da oferta do login. No navegador não desenha nada. */}
      <InterruptorDaEntradaDireta />
      {/* Privacidade, Fale com a Manto e o pedido de exclusão (feature 386, Entrega 3). */}
      <Link
        to="/minha-conta"
        className="flex w-full items-center gap-2 rounded-md px-2 py-2 text-sm font-medium text-white/55 transition-colors hover:bg-white/5 hover:text-white"
      >
        <UserRound className="h-4 w-4" aria-hidden />
        Minha conta
      </Link>
      <button
        type="button"
        onClick={() =>
          logout.mutate(undefined, { onSuccess: () => navigate("/login", { replace: true }) })
        }
        disabled={logout.isPending}
        className="flex w-full items-center gap-2 rounded-md px-2 py-2 text-sm font-medium text-white/55 transition-colors hover:bg-white/5 hover:text-white disabled:opacity-60"
      >
        <LogOut className="h-4 w-4" aria-hidden />
        {logout.isPending ? "Saindo…" : "Sair"}
      </button>
    </div>
  );
}

/**
 * Ícones da barra do celular (feature 385), pela chave do item. Ficam aqui, e não em
 * `navigation.tsx`, para as funções da barra seguirem puras (o verify as executa sem React). O
 * atalho do papel usa o mesmo ícone do item no menu, para a pessoa reconhecer a tela.
 */
const ICONES_DA_BARRA: Record<string, ReactNode> = {
  home: <Home />,
  agenda: <CalendarDays />,
  "novo-evento": <Plus />,
  pagamentos: <WalletCards />,
  talents: <Drama />,
  figurinos: <Shirt />,
  "marketing-painel": <Megaphone />,
  "3d-fila": <Printer />,
  educamanto: <GraduationCap />,
  buscar: <Search />,
  mais: <Menu />,
};

/**
 * Cola do shell com o app: injeta o `NavLink` do react-router no `AppLayout`,
 * monta a navegação RBAC a partir do usuário atual e renderiza as páginas via
 * `<Outlet/>` (layout route — feature 173).
 */
export function AppShell() {
  const { data: user, isLoading } = useCurrentUser();
  const { pathname } = useLocation();
  const navigate = useNavigate();
  // Texto do "Ir para…" (feature 367). Mora aqui, e não no campo, porque o `AppLayout` desenha o
  // topo do menu duas vezes (sidebar e gaveta) e as duas cópias têm de mostrar o mesmo.
  const [busca, setBusca] = useState("");
  // Fechar a folha ou a busca do celular sem escolher nada volta o menu aos grupos.
  const limparBusca = useCallback(() => setBusca(""), []);

  // Ctrl+K / ⌘K leva o foco ao campo que estiver na tela (o da gaveta fechada não existe).
  useEffect(() => {
    const aoTeclar = (event: globalThis.KeyboardEvent) => {
      if (!(event.ctrlKey || event.metaKey) || event.key.toLowerCase() !== "k") return;
      const campo = Array.from(
        document.querySelectorAll<HTMLInputElement>("input[data-busca-menu]"),
      ).find((el) => el.offsetParent !== null);
      if (!campo) return;
      event.preventDefault();
      campo.focus();
      campo.select();
    };
    window.addEventListener("keydown", aoTeclar);
    return () => window.removeEventListener("keydown", aoTeclar);
  }, []);

  // Tocar no aviso do aplicativo abre a tela dele (feature 386). Fora do app, não escuta nada.
  useEffect(
    () =>
      aoTocarNoAviso((link) => {
        if (/^\/portal(\/|$)/.test(link)) window.location.assign(link);
        else navigate(link);
      }),
    [navigate],
  );

  if (isLoading || !user) {
    // RequireAuth já cobre o redirect; aqui é só o esqueleto do shell (FR-012).
    return (
      <div className="min-h-screen bg-bg lg:pl-64">
        {/* Mesma costura do AppLayout — o esqueleto tem que nascer com a mesma silhueta. */}
        <div className="fixed inset-y-0 left-0 hidden w-64 border-r border-sidebar-line bg-sidebar-bg lg:block" />
        <div className="space-y-4 p-6">
          <Skeleton className="h-8 w-1/3" />
          <Skeleton className="h-40 w-full" />
        </div>
      </div>
    );
  }

  const buscando = busca.trim() !== "";
  const resultados = buscando ? buscarNoMenu(user, busca) : [];
  const destaque = itemEmDestaque(user, pathname);
  const novoEvento = acaoNovoEvento(user, pathname);
  const abas = abasDaPagina(user, pathname);
  const barra = barraDoCelular(user, pathname);

  const abrirPrimeiro = (fecharGaveta: () => void) => {
    const primeiro = resultados[0];
    if (!primeiro) return;
    // O catálogo público é outra SPA: sai do app, como o item do menu.
    if (primeiro.external) window.open(primeiro.href, "_blank", "noopener");
    else navigate(primeiro.href);
    setBusca("");
    fecharGaveta();
  };
  const aoTeclarNaBusca = (fecharGaveta: () => void) => (event: KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "Enter") abrirPrimeiro(fecharGaveta);
    if (event.key === "Escape") setBusca("");
  };

  return (
    <AppLayout
      brand={<Brand />}
      // Com texto na busca os grupos dão lugar aos resultados (itens e abas achatados).
      sections={
        buscando
          ? resultados.length > 0
            ? [{ label: "Resultados", items: resultados }]
            : []
          : buildNavSections(user, pathname)
      }
      // A lembrança dos grupos recolhidos é por pessoa: dois logins no mesmo navegador não se pisam.
      collapseStorageKey={`manto.menu.recolhidos.${user.id}`}
      navHeader={(fecharGaveta) => (
        <>
          <label className="relative block">
            <span className="sr-only">Ir para uma página do sistema</span>
            <Search
              aria-hidden
              className="pointer-events-none absolute left-2.5 top-1/2 h-4 w-4 -translate-y-1/2 text-white/50"
            />
            <input
              data-busca-menu
              type="text"
              inputMode="search"
              autoComplete="off"
              value={busca}
              onChange={(event) => setBusca(event.target.value)}
              onKeyDown={aoTeclarNaBusca(fecharGaveta)}
              placeholder="Ir para…"
              // 44 px no celular (alvo de toque); mais baixo na sidebar do computador.
              className="h-11 w-full rounded-md border border-white/15 bg-white/5 pl-8 pr-3 text-sm text-white placeholder:text-white/50 focus:border-sidebar-accent focus:outline-none lg:h-9"
            />
            {!buscando && (
              <kbd className="pointer-events-none absolute right-2 top-1/2 hidden -translate-y-1/2 rounded border border-white/15 px-1.5 py-0.5 font-sans text-[10px] text-white/50 lg:block">
                Ctrl K
              </kbd>
            )}
          </label>
          {buscando && resultados.length === 0 && (
            <p className="px-1 text-xs text-white/60" role="status">
              Nenhuma página encontrada.
            </p>
          )}
          {/* O destaque é da Agenda, que todo papel usa; "Novo evento" é só de quem cria evento e
              fica como "+" ao lado (30/11, pedido do dono). `Link`, e não `NavLink`: a Agenda
              também fica marcada dentro de um evento, e o `NavLink` só marcaria em `/agenda`. */}
          {!buscando && destaque && (
            <div className="flex gap-1.5">
              <Link
                to={destaque.href}
                onClick={fecharGaveta}
                aria-current={destaque.active ? "page" : undefined}
                className={cn(
                  "flex h-11 min-w-0 flex-1 items-center justify-center gap-2 rounded-md text-sm font-semibold text-sidebar-accent transition-colors lg:h-9 [&>svg]:h-4 [&>svg]:w-4",
                  destaque.active
                    ? "bg-sidebar-accent/30 ring-1 ring-inset ring-sidebar-accent/60"
                    : "bg-sidebar-accent/15 hover:bg-sidebar-accent/25",
                )}
              >
                {destaque.icon}
                {destaque.label}
              </Link>
              {novoEvento && (
                <Link
                  to={novoEvento.href}
                  onClick={fecharGaveta}
                  aria-label={novoEvento.label}
                  title={novoEvento.label}
                  aria-current={novoEvento.active ? "page" : undefined}
                  className={cn(
                    "flex h-11 w-11 shrink-0 items-center justify-center rounded-md text-sidebar-accent transition-colors lg:h-9 lg:w-9 [&>svg]:h-4 [&>svg]:w-4",
                    novoEvento.active
                      ? "bg-sidebar-accent/30 ring-1 ring-inset ring-sidebar-accent/60"
                      : "bg-sidebar-accent/15 hover:bg-sidebar-accent/25",
                  )}
                >
                  {novoEvento.icon}
                </Link>
              )}
            </div>
          )}
        </>
      )}
      footer={<SidebarFooter user={user} />}
      mobileTitle={tituloDaPagina(user, pathname)}
      onMenuFechado={limparBusca}
      barraInferior={({ abrirMais, abrirBusca }): ItemDaBarra[] =>
        barra.map((item) => ({
          key: item.key,
          label: item.label,
          icon: ICONES_DA_BARRA[item.key],
          href: item.href,
          active: item.active,
          onSelect: item.acao === "mais" ? abrirMais : item.acao === "buscar" ? abrirBusca : undefined,
          ariaLabel:
            item.key === "novo-evento" ? "Novo evento" : item.acao === "mais" ? "Mais: menu completo" : undefined,
        }))
      }
      // Sino de notificações (feature 272). O revendedor EducaManto não recebe nenhum `kind` da
      // v1, então para ele o slot fica vazio.
      headerActions={isRevendedorOnly(user) ? undefined : <NotificacoesBell />}
      renderLink={({ item, className, children, onNavigate }) => (
        <NavLink
          to={item.href}
          className={className}
          onClick={() => {
            onNavigate();
            // Chegou onde queria: o menu volta aos grupos.
            setBusca("");
          }}
        >
          {children}
        </NavLink>
      )}
    >
      {/* Faixa "eventos sumiram do Google Agenda" (feature 303): antes do Outlet para não remontar
          na navegação e valer o sticky pela página inteira. Para todo usuário — quem decide se
          ela aparece é o `pode_ver` do servidor, não um teste de papel aqui. */}
      <FaixaSumidosGoogle />
      {/* Só no aplicativo de celular, depois do login: entrada direta e avisos (feature 386). */}
      <OfertasDepoisDoLogin />
      {/* Abas do módulo (feature 367): as páginas irmãs que o menu juntou num item. Ficam no shell
          para nenhuma página precisar conhecê-las. */}
      {abas && <AbasDoModulo titulo={abas.titulo} abas={abas.abas} />}
      <Outlet />
    </AppLayout>
  );
}
