import { useEffect } from "react";
import { Outlet, NavLink, Link, useLocation, useNavigate } from "react-router-dom";
import { CalendarDays, History, MailQuestion, User } from "lucide-react";
import { assetUrl } from "@manto/api-client";
import { BarraInferior, Button, Foto, ThemeSwitch, useTecladoAberto } from "@manto/ui";
import { OfertasDepoisDoLogin, aoTocarNoAviso } from "@manto/nativo";
import { useCurrentTalent, usePortalLogout } from "../lib/portalAuth";
import { useAgenda } from "../lib/portalAgenda";
import { usePendingRatings } from "../lib/portalRatings";

const NAV_ITEMS = [
  { to: "/agenda", label: "Agenda", icon: CalendarDays },
  { to: "/convites", label: "Convites", icon: MailQuestion },
  { to: "/historico", label: "Histórico", icon: History },
  { to: "/perfil", label: "Perfil", icon: User },
];

/** Shell mobile-first do Portal do Artista: header + conteúdo + navegação inferior fixa. */
export function PortalShell() {
  const { data: talent } = useCurrentTalent();
  const logout = usePortalLogout();
  const { data: agenda } = useAgenda();
  const { data: ratings } = usePendingRatings();
  const { pathname } = useLocation();
  const navigate = useNavigate();
  const tecladoAberto = useTecladoAberto();

  // Tocar no aviso do aplicativo abre a tela dele (feature 386). O link vem com o prefixo do
  // Portal (`/portal/convites`); o roteador daqui já está dentro dele (em desenvolvimento, na raiz).
  useEffect(
    () =>
      aoTocarNoAviso((link) => {
        const noPortal = /^\/portal(\/.*)?$/.exec(link);
        if (noPortal) navigate(noPortal[1] || "/");
        else window.location.assign(link);
      }),
    [navigate],
  );

  const pendingByRoute: Record<string, number> = {
    "/convites": agenda?.pending_invites.length ?? 0,
    "/historico": ratings?.rateable_event_ids.length ?? 0,
  };

  return (
    <div className="flex min-h-screen flex-col bg-bg">
      {/* `pt` da área segura: com `viewport-fit=cover` (385) o topo do app instalado é nosso. */}
      <header className="sticky top-0 z-10 flex items-center justify-between gap-3 border-b border-line bg-panel px-4 pb-3 pt-[calc(0.75rem+env(safe-area-inset-top))]">
        <Link to="/perfil" className="flex min-h-[44px] min-w-0 flex-1 items-center gap-3">
          <Foto
            src={assetUrl(talent?.photo_face_url)}
            alt=""
            className="h-9 w-9 shrink-0 rounded-full object-cover"
            fallback={
              <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-accent-soft text-sm font-semibold text-accent">
                {(talent?.artistic_name || talent?.full_name || "?").charAt(0).toUpperCase()}
              </span>
            }
          />
          <span className="min-w-0">
            <span className="block truncate text-sm font-semibold text-ink">
              {talent?.artistic_name || talent?.full_name}
            </span>
            <span className="block text-xs text-muted">Ver meu perfil</span>
          </span>
        </Link>
        {/* Compacto porque o header do portal é apertado no celular — e obrigatório: o portal
            também adota o tema escuro, e sem um interruptor quem tem o sistema no escuro ficaria
            preso nele sem saída. */}
        <ThemeSwitch tom="claro" compacto />
        <Button
          variant="ghost"
          size="sm"
          className="min-h-[44px] shrink-0"
          loading={logout.isPending}
          onClick={() => logout.mutate()}
        >
          Sair
        </Button>
      </header>

      <main className="flex-1 pb-[calc(5rem+env(safe-area-inset-bottom))]">
        <Outlet />
      </main>

      {/* Só no aplicativo de celular, depois do login: entrada direta e avisos (feature 386). */}
      <OfertasDepoisDoLogin />

      {/* Feature 385: a mesma barra do sistema interno (mesmo visual, mesma área segura). */}
      <BarraInferior
        escondida={tecladoAberto}
        itens={NAV_ITEMS.map(({ to, label, icon: Icon }) => ({
          key: to,
          label,
          href: to,
          icon: <Icon />,
          // Mesma regra do `NavLink` que estava aqui: a aba e as rotas abaixo dela.
          active: pathname === to || pathname.startsWith(`${to}/`),
          badge: pendingByRoute[to] ?? 0,
        }))}
        renderLink={({ item, className, children }) => (
          <NavLink to={item.href ?? "/"} className={className} aria-current={item.active ? "page" : undefined}>
            {children}
          </NavLink>
        )}
      />
    </div>
  );
}
