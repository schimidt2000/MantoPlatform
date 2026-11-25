import type { ReactNode } from "react";
import {
  BarChart3,
  BookOpen,
  Boxes,
  CircleDollarSign,
  Calculator,
  CalendarDays,
  Clapperboard,
  ClipboardCheck,
  Clock,
  ContactRound,
  DollarSign,
  FileSpreadsheet,
  Filter,
  FileText,
  GraduationCap,
  Handshake,
  History,
  Home,
  LineChart,
  ListChecks,
  Megaphone,
  MessageCircle,
  Nfc,
  Package,
  PenSquare,
  Plus,
  Printer,
  QrCode,
  Receipt,
  RefreshCw,
  Repeat,
  Scissors,
  Settings,
  ShieldCheck,
  Shirt,
  SlidersHorizontal,
  Star,
  Target,
  Trash2,
  Users,
  Video,
  Wallet,
  WalletCards,
} from "lucide-react";
import type { NavSectionData } from "@manto/ui";
import type { AuthUser } from "./types";

/**
 * Config declarativa da navegação do shell (feature 173), portada de
 * `app/templates/base.html` — mesma ordem, mesmos rótulos e mesmas regras de
 * visibilidade por papel EFETIVO. Migração 177 fechou os últimos itens que ainda
 * apontavam para telas clássicas (Gastos, Orçamento, Formulários, Avaliação de
 * Casting) — `external: true` só resta no link "Catálogo" (superfície pública,
 * intencionalmente fora da SPA interna).
 */

interface NavItemConfig {
  key: string;
  label: string;
  href: string;
  icon: ReactNode;
  external?: boolean;
  hint?: string;
  isActive: (pathname: string) => boolean;
  isVisible: (user: AuthUser) => boolean;
}

interface NavSectionConfig {
  label?: string;
  items: NavItemConfig[];
}

/** Papéis efetivos: com "Ver como" ativo, o usuário conta só com o papel simulado. */
function effectiveRoles(user: AuthUser): string[] {
  return user.impersonating ? [user.impersonating] : user.roles;
}

function hasRole(user: AuthUser, ...names: string[]): boolean {
  const roles = effectiveRoles(user);
  return names.some((name) => roles.includes(name));
}

/** Perfil restrito (feature 078): só REVENDEDOR_EDUCAMANTO — vê apenas Agenda + EducaManto. */
function isRevendedorOnly(user: AuthUser): boolean {
  const roles = effectiveRoles(user);
  return roles.includes("REVENDEDOR_EDUCAMANTO") && roles.length === 1;
}

const everyone = () => true;
const notRevendedor = (user: AuthUser) => !isRevendedorOnly(user);

const SECTIONS: NavSectionConfig[] = [
  {
    items: [
      {
        key: "home",
        label: "Home",
        href: "/",
        icon: <Home />,
        isActive: (path) => path === "/",
        isVisible: notRevendedor,
      },
      {
        key: "agenda",
        label: "Agenda",
        href: "/agenda",
        icon: <CalendarDays />,
        isActive: (path) =>
          path === "/agenda" || (path.startsWith("/events/") && path !== "/events/new"),
        isVisible: everyone,
      },
      {
        key: "catalogo-publico",
        label: "Catálogo",
        href: "/catalogo/",
        icon: <BookOpen />,
        external: true,
        hint: "Abre o catálogo público em outra aba",
        isActive: () => false,
        isVisible: everyone,
      },
      {
        key: "gastos-extras",
        label: "Gastos Extras",
        href: "/gastos",
        icon: <Receipt />,
        isActive: (path) => path === "/gastos",
        isVisible: notRevendedor,
      },
      {
        // Feature 363: só para quem tem jornada vigente, decidido pelo backend (`bate_ponto` é do
        // papel REAL: com "Ver como" ligado o Superadmin continua vendo e batendo o próprio ponto).
        key: "meu-ponto",
        label: "Meu ponto",
        href: "/ponto",
        icon: <Clock />,
        isActive: (path) => path === "/ponto",
        isVisible: (user) => user.bate_ponto === true,
      },
    ],
  },
  {
    label: "Casting",
    items: [
      {
        key: "talents",
        label: "Banco de Talentos",
        href: "/talents",
        icon: <Users />,
        isActive: (path) => path.startsWith("/talents"),
        isVisible: notRevendedor,
      },
      {
        key: "avaliacao-casting",
        label: "Avaliação de Casting",
        href: "/casting/avaliacoes",
        icon: <ClipboardCheck />,
        isActive: (path) => path === "/casting/avaliacoes",
        isVisible: notRevendedor,
      },
    ],
  },
  {
    label: "Produção",
    items: [
      {
        key: "figurinos",
        label: "Figurinos",
        href: "/figurinos",
        icon: <Shirt />,
        hint: "Fichas dos personagens",
        isActive: (path) => path.startsWith("/figurinos") && !path.startsWith("/figurinos/producao"),
        isVisible: notRevendedor,
      },
      {
        // Feature 225 — ao lado das fichas de propósito: uma descreve o figurino pronto, a
        // outra acompanha o que ainda está sendo feito.
        //
        // 225f: um item só para os três tipos de pedido (produção, manutenção e compra). Eles
        // são o MESMO objeto no banco, discriminado por `kind`, e dois itens de menu para uma
        // tabela só era porta duplicada. O rótulo cita a compra porque este é o único letreiro
        // que ela tem — quem procura onde pedir uma compra não clicaria em "Produção de
        // Figurinos". O recorte por tipo virou aba, e a aba mora na URL (`?tipo=compra`).
        key: "figurinos-producao",
        label: "Produção e Compras",
        href: "/figurinos/producao",
        icon: <Scissors />,
        hint: "Pedidos de produção, conserto e compra",
        isVisible: notRevendedor,
        isActive: (path) => path.startsWith("/figurinos/producao") || path.startsWith("/compras"),
      },
    ],
  },
  {
    // Feature 200 — visível só para quem opera as impressões (Artista 3D) e o Superadmin.
    label: "Impressão 3D",
    items: [
      {
        key: "3d-fila",
        label: "Fila de Impressão",
        href: "/3d/fila",
        icon: <Printer />,
        hint: "Presentes 3D pendentes dos eventos SHOW",
        isActive: (path) => path === "/3d/fila",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "ARTISTA_3D", "SUPERADMIN"),
      },
      {
        key: "3d-acervo",
        label: "Acervo 3D",
        href: "/3d/acervo",
        icon: <Boxes />,
        hint: "Catálogo dos modelos base",
        isActive: (path) => path === "/3d/acervo",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "ARTISTA_3D", "SUPERADMIN"),
      },
      {
        // Feature 255 — as tags NFC embutidas nas peças entregues (luminárias).
        key: "3d-tags",
        label: "Tags NFC",
        href: "/3d/tags",
        icon: <Nfc />,
        hint: "Códigos das tags das peças entregues",
        isActive: (path) => path === "/3d/tags",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "ARTISTA_3D", "SUPERADMIN"),
      },
    ],
  },
  {
    // Feature 204 — visível só para quem opera o marketing e o Superadmin.
    label: "Marketing",
    items: [
      {
        key: "marketing-painel",
        label: "Painel de Marketing",
        href: "/marketing/painel",
        icon: <Megaphone />,
        hint: "Planejamento das postagens (Kanban ou tabela)",
        isActive: (path) => path === "/marketing/painel",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN"),
      },
      {
        key: "marketing-metas",
        label: "Metas de Frequência",
        href: "/marketing/metas",
        icon: <Target />,
        hint: "Quais assuntos estão pedindo post",
        isActive: (path) => path === "/marketing/metas",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN"),
      },
      {
        // Feature 256 — histórico do auditor de marketing (exports da Meta/Google, reembolso).
        key: "marketing-desempenho",
        label: "Desempenho",
        href: "/marketing/desempenho",
        icon: <LineChart />,
        hint: "Alcance, gasto por campanha, leads e rodadas do auditor",
        isActive: (path) => path === "/marketing/desempenho",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN"),
      },
      {
        // Feature 345 — o que a rotina propõe (o Superadmin aprova) e o diário do porquê.
        key: "marketing-decisoes",
        label: "Decisões",
        href: "/marketing/decisoes",
        icon: <ListChecks />,
        hint: "Propostas da rotina para aprovar e diário de decisões",
        isActive: (path) => path === "/marketing/decisoes",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN"),
      },
      {
        // Feature 345 — o que pode ir para anúncio (autoral × licenciado).
        key: "marketing-temas",
        label: "Temas e licença",
        href: "/marketing/temas",
        icon: <ShieldCheck />,
        hint: "Autoral ou licenciado; o que está liberado para anúncio",
        isActive: (path) => path === "/marketing/temas",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN"),
      },
      {
        // A revisão de mídia é etapa do marketing (feature 088), não da produção de figurino —
        // mora ao lado do painel que planeja a postagem que essa mídia vai virar. Segue visível
        // para toda a equipe interna: quem grava e quem aprova nem sempre é do marketing.
        key: "revisao",
        label: "Revisão",
        href: "/revisao",
        icon: <Clapperboard />,
        hint: "Espaços de revisão de mídia",
        isActive: (path) => path.startsWith("/revisao"),
        isVisible: notRevendedor,
      },
      {
        // Feature 205 — o canal de venda self-service é operado pelo Comercial.
        key: "virtuais-campanhas",
        label: "Interações Virtuais",
        href: "/virtuais/campanhas",
        icon: <Video />,
        hint: "Campanhas de chamadas ao vivo e vídeos gravados",
        isActive: (path) => path.startsWith("/virtuais/campanhas"),
        isVisible: (user) => notRevendedor(user) && hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
      {
        // Feature 205 US5 — o talento e a produção acompanham daqui o que precisa ser gravado.
        key: "virtuais-producao",
        label: "Fila de Produção",
        href: "/virtuais/producao",
        icon: <Clapperboard />,
        hint: "O que precisa ser gravado e entregue",
        isActive: (path) => path === "/virtuais/producao",
        isVisible: (user) =>
          notRevendedor(user) && hasRole(user, "COMERCIAL", "CASTING", "SUPERADMIN"),
      },
      {
        key: "virtuais-devolucoes",
        label: "Devoluções Virtuais",
        href: "/virtuais/devolucoes",
        icon: <CircleDollarSign />,
        hint: "Pagamentos a devolver por horário indisponível",
        isActive: (path) => path === "/virtuais/devolucoes",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
    ],
  },
  {
    label: "Comercial",
    items: [
      {
        key: "novo-evento",
        label: "Novo Evento",
        href: "/events/new",
        icon: <Plus />,
        isActive: (path) => path === "/events/new",
        isVisible: (user) => notRevendedor(user) && hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
      {
        key: "vendas",
        label: "Pipeline de Vendas",
        href: "/vendas",
        icon: <BarChart3 />,
        isActive: (path) => path.startsWith("/vendas"),
        isVisible: (user) =>
          notRevendedor(user) &&
          (hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN") ||
            user.is_educamanto_responsavel),
      },
      {
        // Feature 325: o WhatsApp da Manto dentro da Plataforma. Quem decide é o servidor
        // (`conversas_ligadas` = papel REAL Comercial/Superadmin E o módulo configurado); sem o
        // módulo ligado, o item não existe (FR-015).
        key: "conversas",
        label: "Conversas",
        href: "/conversas",
        icon: <MessageCircle />,
        isActive: (path) => path.startsWith("/conversas"),
        isVisible: (user) => notRevendedor(user) && user.conversas_ligadas === true,
      },
      {
        // Feature 335: até onde chegou cada conversa nova do período. O mesmo acesso das Conversas.
        key: "funil",
        label: "Funil",
        href: "/funil",
        icon: <Filter />,
        isActive: (path) => path.startsWith("/funil"),
        isVisible: (user) => notRevendedor(user) && user.conversas_ligadas === true,
      },
      {
        key: "clientes",
        label: "Clientes",
        href: "/clientes",
        icon: <Users />,
        isActive: (path) => path.startsWith("/clientes") && !path.includes("avaliacoes"),
        isVisible: (user) =>
          notRevendedor(user) && hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN"),
      },
      {
        key: "avaliacoes-clientes",
        label: "Avaliações",
        href: "/clientes/avaliacoes",
        icon: <Star />,
        isActive: (path) => path === "/clientes/avaliacoes",
        isVisible: (user) =>
          notRevendedor(user) && hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN"),
      },
      {
        key: "admin-catalogo",
        label: "Gerenciar catálogo",
        href: "/admin/catalogo",
        icon: <PenSquare />,
        hint: "Criar e editar produtos do catálogo",
        isActive: (path) => path.startsWith("/admin/catalogo"),
        isVisible: (user) => notRevendedor(user) && hasRole(user, "SUPERADMIN"),
      },
      {
        key: "comissoes",
        label: "Comissões",
        href: "/financeiro/comissoes",
        icon: <DollarSign />,
        isActive: (path) => path === "/financeiro/comissoes",
        isVisible: (user) =>
          notRevendedor(user) &&
          (hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN") ||
            user.is_educamanto_responsavel),
      },
      {
        // Feature 318: o "É esta?" do PIX lido do aviso do banco — Comercial, Financeiro e
        // Superadmin respondem (decisão do dono). Fica aqui porque a seção Financeiro não aparece
        // para a Comercial.
        key: "pix-recebidos",
        label: "PIX recebidos",
        href: "/pix",
        icon: <QrCode />,
        isActive: (path) => path === "/pix",
        isVisible: (user) =>
          notRevendedor(user) && hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN"),
      },
      {
        key: "formularios",
        label: "Formulários",
        href: "/formularios",
        icon: <FileText />,
        isActive: (path) => path === "/formularios",
        isVisible: (user) =>
          notRevendedor(user) && hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN"),
      },
    ],
  },
  {
    label: "Financeiro",
    items: [
      {
        key: "financeiro",
        label: "Painel Financeiro",
        href: "/financeiro",
        icon: <Wallet />,
        isActive: (path) => path === "/financeiro",
        isVisible: (user) => hasRole(user, "FINANCEIRO", "SUPERADMIN"),
      },
      {
        key: "pagamentos",
        label: "Pagamentos",
        href: "/financeiro/pagamentos",
        icon: <WalletCards />,
        isActive: (path) => path === "/financeiro/pagamentos",
        isVisible: (user) => hasRole(user, "FINANCEIRO", "SUPERADMIN"),
      },
      {
        key: "gastos-recorrentes",
        label: "Gastos Recorrentes",
        href: "/gastos/recorrentes",
        icon: <Repeat />,
        isActive: (path) => path === "/gastos/recorrentes",
        isVisible: (user) => hasRole(user, "FINANCEIRO", "SUPERADMIN"),
      },
      {
        // Feature 352: o cadastro que preenche o gasto extra; arrumar é do Financeiro.
        key: "fornecedores",
        label: "Fornecedores",
        href: "/gastos/fornecedores",
        icon: <Handshake />,
        isActive: (path) => path === "/gastos/fornecedores",
        isVisible: (user) => hasRole(user, "FINANCEIRO", "SUPERADMIN"),
      },
      {
        // Feature 312: o Financeiro lê a página de Cancelamentos (devoluções a pagar, retido do
        // mês). Para ele o item mora aqui; o Superadmin continua achando-o em Sistema.
        key: "financeiro-cancelamentos",
        label: "Cancelamentos", // o nome da página (feature 315)
        href: "/events/cancelamentos",
        icon: <Trash2 />,
        isActive: (path) => path.startsWith("/events/cancelamentos"),
        isVisible: (user) => hasRole(user, "FINANCEIRO") && !hasRole(user, "SUPERADMIN"),
      },
    ],
  },
  {
    label: "Ferramentas",
    items: [
      {
        key: "calc-orcamento",
        label: "Calc. Orçamento",
        href: "/orcamento",
        icon: <Calculator />,
        isActive: (path) => path === "/orcamento",
        isVisible: (user) => hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
      {
        key: "config-precos",
        label: "Config. Preços",
        href: "/orcamento/configuracoes",
        icon: <SlidersHorizontal />,
        isActive: (path) => path === "/orcamento/configuracoes",
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
      {
        key: "orcamentos",
        label: "Orçamentos",
        href: "/orcamento/historico",
        icon: <FileSpreadsheet />,
        isActive: (path) => path === "/orcamento/historico",
        isVisible: (user) => hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
      {
        key: "educamanto",
        label: "EducaManto",
        href: "/educamanto",
        icon: <GraduationCap />,
        isActive: (path) => path === "/educamanto",
        isVisible: (user) =>
          hasRole(user, "COMERCIAL", "SUPERADMIN", "ENSAIO", "REVENDEDOR_EDUCAMANTO"),
      },
      {
        key: "educamanto-musicais",
        label: "Musicais EducaManto",
        href: "/educamanto/musicais",
        icon: <Package />,
        isActive: (path) => path.startsWith("/educamanto/musicais"),
        isVisible: (user) => hasRole(user, "COMERCIAL", "SUPERADMIN"),
      },
      {
        key: "educamanto-historico",
        label: "Histórico EducaManto",
        href: "/educamanto/historico",
        icon: <History />,
        isActive: (path) => path === "/educamanto/historico",
        isVisible: (user) =>
          hasRole(user, "COMERCIAL", "SUPERADMIN", "ENSAIO", "REVENDEDOR_EDUCAMANTO"),
      },
    ],
  },
  {
    label: "Sistema",
    items: [
      {
        // Feature 363: jornada, ponto, ausências e férias da equipe. `pode_gerir_rh` é do papel
        // REAL (o mesmo gate das rotas): atestado é dado de saúde, e o "Ver como" não o fecha.
        key: "rh",
        label: "RH",
        href: "/rh",
        icon: <ContactRound />,
        isActive: (path) => path.startsWith("/rh"),
        isVisible: (user) => user.pode_gerir_rh === true,
      },
      {
        key: "admin-usuarios",
        label: "Usuários",
        href: "/admin/usuarios",
        icon: <Users />,
        isActive: (path) => path.startsWith("/admin/usuarios"),
        isVisible: (user) => hasRole(user, "SUPERADMIN", "FINANCEIRO"),
      },
      {
        key: "admin-config",
        label: "Administração",
        href: "/admin/configuracoes",
        icon: <Settings />,
        isActive: (path) =>
          path.startsWith("/admin") &&
          !path.startsWith("/admin/usuarios") &&
          !path.startsWith("/admin/catalogo") &&
          !path.startsWith("/admin/desempenho") &&
          !path.startsWith("/admin/logs") &&
          !path.startsWith("/admin/sync"),
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
      {
        key: "admin-desempenho",
        label: "Desempenho",
        href: "/admin/desempenho",
        icon: <LineChart />,
        isActive: (path) => path.startsWith("/admin/desempenho"),
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
      {
        key: "admin-logs",
        label: "Logs",
        href: "/admin/logs",
        icon: <ListChecks />,
        isActive: (path) => path.startsWith("/admin/logs"),
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
      {
        key: "admin-sync",
        label: "Sincronização Agenda",
        href: "/admin/sync",
        icon: <RefreshCw />,
        isActive: (path) => path.startsWith("/admin/sync"),
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
      {
        // Feature 224: a página dos cancelados — eles saem da agenda e das listas de propósito
        // (feature 312) e se veem aqui, no card do período e na tela de cada um —, e é aqui que se
        // vê o pedido do Comercial esperando decisão. O Financeiro a acha na seção Financeiro.
        key: "events-cancelamentos",
        label: "Cancelamentos",
        href: "/events/cancelamentos",
        icon: <Trash2 />,
        isActive: (path) => path.startsWith("/events/cancelamentos"),
        isVisible: (user) => hasRole(user, "SUPERADMIN"),
      },
    ],
  },
];

/** Monta as seções visíveis para o usuário na rota atual (grupos vazios somem). */
export function buildNavSections(user: AuthUser, pathname: string): NavSectionData[] {
  return SECTIONS.map((section) => ({
    label: section.label,
    items: section.items
      .filter((item) => item.isVisible(user))
      .map((item) => ({
        key: item.key,
        label: item.label,
        href: item.href,
        icon: item.icon,
        external: item.external,
        hint: item.hint,
        active: item.isActive(pathname),
      })),
  })).filter((section) => section.items.length > 0);
}
