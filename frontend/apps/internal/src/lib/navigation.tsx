import type { ReactNode } from "react";
import {
  BarChart3,
  BookOpen,
  Calculator,
  CalendarDays,
  Clapperboard,
  ClipboardCheck,
  Clock,
  ContactRound,
  DollarSign,
  Drama,
  FileText,
  GraduationCap,
  Home,
  Megaphone,
  MessageCircle,
  PackageX,
  PenSquare,
  Plus,
  Printer,
  QrCode,
  Receipt,
  Scissors,
  Settings,
  Shirt,
  Trash2,
  UserCog,
  Users,
  Video,
  Wallet,
  WalletCards,
} from "lucide-react";
import type { NavItemData, NavSectionData } from "@manto/ui";
import type { AuthUser } from "./types";

/**
 * Config declarativa da navegação do shell. Feature 367: o menu segue a ordem do trabalho
 * (Comercial → Elenco e produção → Marketing → Financeiro → Sistema) e as páginas irmãs viram UM
 * item com abas. É a generalização do que a 225f fez à mão em "Produção e compras": um item, o
 * recorte por aba, a aba no endereço.
 *
 * Regras que este arquivo guarda sozinho (o shell só desenha):
 * - Página irmã nova entra como ABA de um item que já existe, com a mesma `isVisible` que teria
 *   como item. Não se cria item novo para página irmã.
 * - Cada aba aponta para uma rota-raiz de `App.tsx`; nenhuma rota mudou.
 * - A visibilidade é do papel EFETIVO ("Ver como" conta), salvo os sinais que o servidor manda
 *   prontos (`conversas_ligadas`, `bate_ponto`, `pode_gerir_rh`). Quem autoriza de verdade é cada
 *   rota da API; o menu só não mostra o que a pessoa não abriria.
 * - `verify_367.py` compara, pessoa a pessoa, os endereços deste menu com os do menu de antes.
 */

type Visivel = (user: AuthUser) => boolean;
type Ativo = (pathname: string) => boolean;

interface NavTabConfig {
  key: string;
  label: string;
  href: string;
  isActive: Ativo;
  isVisible: Visivel;
}

interface NavItemConfig {
  key: string;
  label: string;
  icon: ReactNode;
  /** Item simples. Com `tabs`, o endereço é o da primeira aba que a pessoa vê. */
  href?: string;
  external?: boolean;
  hint?: string;
  isActive?: Ativo;
  isVisible?: Visivel;
  tabs?: NavTabConfig[];
  /**
   * O item que todo mundo usa: sai da lista e vira o botão em destaque no alto do menu (FR-008).
   * Só um item leva a marca. Continua na busca e na conta de endereços.
   */
  destaque?: boolean;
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

const everyone: Visivel = () => true;
const notRevendedor: Visivel = (user) => !isRevendedorOnly(user);
const exato =
  (href: string): Ativo =>
  (path) =>
    path === href;
const comeca =
  (prefixo: string): Ativo =>
  (path) =>
    path.startsWith(prefixo);

// Gates que se repetem (os mesmos do menu de antes; o nome diz quem passa).
const comercial: Visivel = (user) => hasRole(user, "COMERCIAL", "SUPERADMIN");
const comercialInterno: Visivel = (user) => notRevendedor(user) && comercial(user);
const vendaOuFinanceiro: Visivel = (user) =>
  notRevendedor(user) && hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN");
/** Pipeline e Comissões também abrem para o responsável EducaManto (feature 109). */
const vendaOuResponsavel: Visivel = (user) =>
  notRevendedor(user) &&
  (hasRole(user, "COMERCIAL", "FINANCEIRO", "SUPERADMIN") || user.is_educamanto_responsavel);
/** Feature 325: quem decide é o servidor (papel REAL Comercial/Superadmin E o módulo configurado). */
const conversas: Visivel = (user) => notRevendedor(user) && user.conversas_ligadas === true;
const financeiro: Visivel = (user) => hasRole(user, "FINANCEIRO", "SUPERADMIN");
/** Feature 399: os mesmos quatro papéis de `PAPEIS_EQUIPE` (`app/api/cobrancas_material_read.py`). */
const cobrancasDeMaterial: Visivel = (user) =>
  notRevendedor(user) && hasRole(user, "FIGURINO", "CASTING", "FINANCEIRO", "SUPERADMIN");
const valoresFechados: Visivel = (user) => hasRole(user, "CASTING", "FINANCEIRO", "SUPERADMIN");
/** Quem vê os valores fechados sem ver a Planilha: o Casting. */
const soValoresFechados: Visivel = (user) => valoresFechados(user) && !financeiro(user);
const superadmin: Visivel = (user) => hasRole(user, "SUPERADMIN");
const artista3d: Visivel = (user) => notRevendedor(user) && hasRole(user, "ARTISTA_3D", "SUPERADMIN");
const marketing: Visivel = (user) => notRevendedor(user) && hasRole(user, "MARKETING", "SUPERADMIN");
// Feature 389: as tags NFC da luminária são também do Marketing (grava vídeo, tira foto, muda a
// campanha); fila e acervo 3D seguem só com o Artista 3D.
const tagsNfc: Visivel = (user) =>
  notRevendedor(user) && hasRole(user, "ARTISTA_3D", "MARKETING", "SUPERADMIN");
const educamantoUso: Visivel = (user) =>
  hasRole(user, "COMERCIAL", "SUPERADMIN", "ENSAIO", "REVENDEDOR_EDUCAMANTO");
/** Feature 363: `pode_gerir_rh` é do papel REAL (atestado é dado de saúde; o "Ver como" não o fecha). */
const rh: Visivel = (user) => user.pode_gerir_rh === true;

/**
 * "Novo evento" é ação, não lugar, e só de quem cria evento: vira o "+" ao lado do botão da Agenda
 * (FR-008). O destaque do alto é da Agenda, que todos os papéis usam.
 */
const NOVO_EVENTO = {
  key: "novo-evento",
  label: "Novo evento",
  href: "/events/new",
  icon: <Plus />,
  isVisible: comercialInterno,
};

const SECTIONS: NavSectionConfig[] = [
  {
    items: [
      {
        key: "home",
        label: "Início",
        href: "/",
        icon: <Home />,
        isActive: exato("/"),
        isVisible: notRevendedor,
      },
      {
        key: "agenda",
        label: "Agenda",
        href: "/agenda",
        icon: <CalendarDays />,
        // Os cancelados têm item próprio (Financeiro): sem a exceção, dois itens acenderiam juntos.
        isActive: (path) =>
          path === "/agenda" ||
          (path.startsWith("/events/") &&
            path !== "/events/new" &&
            !path.startsWith("/events/cancelamentos")),
        isVisible: everyone,
        destaque: true,
      },
      {
        // Feature 363: só para quem tem jornada vigente, decidido pelo backend (`bate_ponto` é do
        // papel REAL: com "Ver como" ligado o Superadmin continua vendo e batendo o próprio ponto).
        key: "meu-ponto",
        label: "Meu ponto",
        href: "/ponto",
        icon: <Clock />,
        isActive: exato("/ponto"),
        isVisible: (user) => user.bate_ponto === true,
      },
    ],
  },
  {
    // A venda começa aqui: conversa → orçamento → venda → cliente. Tudo o que a Comercial usa no
    // dia fica neste grupo (antes estava em quatro).
    label: "Comercial",
    items: [
      {
        key: "conversas",
        label: "Conversas",
        href: "/conversas",
        icon: <MessageCircle />,
        isActive: comeca("/conversas"),
        isVisible: conversas,
      },
      {
        key: "orcamentos-modulo",
        label: "Orçamentos",
        icon: <Calculator />,
        tabs: [
          {
            key: "calc-orcamento",
            label: "Calculadora",
            href: "/orcamento",
            // O resultado de um orçamento (`/orcamento/<id>`) pertence à calculadora.
            isActive: (path) =>
              path === "/orcamento" ||
              (path.startsWith("/orcamento/") &&
                path !== "/orcamento/historico" &&
                path !== "/orcamento/configuracoes"),
            isVisible: comercial,
          },
          {
            key: "orcamentos",
            label: "Histórico",
            href: "/orcamento/historico",
            isActive: exato("/orcamento/historico"),
            isVisible: comercial,
          },
          {
            key: "config-precos",
            label: "Preços",
            href: "/orcamento/configuracoes",
            isActive: exato("/orcamento/configuracoes"),
            isVisible: superadmin,
          },
        ],
      },
      {
        key: "vendas-modulo",
        label: "Vendas",
        icon: <BarChart3 />,
        tabs: [
          {
            key: "vendas",
            label: "Pipeline",
            href: "/vendas",
            isActive: comeca("/vendas"),
            isVisible: vendaOuResponsavel,
          },
          {
            // Feature 335: até onde chegou cada conversa nova do período. O mesmo acesso das Conversas.
            key: "funil",
            label: "Funil",
            href: "/funil",
            isActive: comeca("/funil"),
            isVisible: conversas,
          },
        ],
      },
      {
        key: "clientes-modulo",
        label: "Clientes",
        icon: <Users />,
        tabs: [
          {
            key: "clientes",
            label: "Lista",
            href: "/clientes",
            // Ficha, pós-evento e aniversários são da lista. As duas últimas não são abas: quem as
            // libera é `flags.pode_editar_base`, que só a API de clientes devolve (o menu não decide
            // RBAC que o servidor não mandou).
            isActive: (path) =>
              path.startsWith("/clientes") &&
              path !== "/clientes/parceiros" &&
              path !== "/clientes/avaliacoes" &&
              path !== "/clientes/creditos",
            isVisible: vendaOuFinanceiro,
          },
          {
            key: "clientes-parceiros",
            label: "Parceiros",
            href: "/clientes/parceiros",
            isActive: exato("/clientes/parceiros"),
            isVisible: vendaOuFinanceiro,
          },
          {
            key: "avaliacoes-clientes",
            label: "Avaliações",
            href: "/clientes/avaliacoes",
            isActive: exato("/clientes/avaliacoes"),
            isVisible: vendaOuFinanceiro,
          },
          {
            // Feature 400: a régua do servidor (`_can_request_delete`), sem o Financeiro.
            key: "clientes-creditos",
            label: "Créditos",
            href: "/clientes/creditos",
            isActive: exato("/clientes/creditos"),
            isVisible: (user) => notRevendedor(user) && hasRole(user, "COMERCIAL", "SUPERADMIN"),
          },
        ],
      },
      {
        key: "formularios",
        label: "Formulários",
        href: "/formularios",
        icon: <FileText />,
        isActive: exato("/formularios"),
        isVisible: vendaOuFinanceiro,
      },
      {
        key: "educamanto-modulo",
        label: "EducaManto",
        icon: <GraduationCap />,
        tabs: [
          {
            key: "educamanto",
            label: "Calculadora",
            href: "/educamanto",
            isActive: exato("/educamanto"),
            isVisible: educamantoUso,
          },
          {
            key: "educamanto-musicais",
            label: "Musicais",
            href: "/educamanto/musicais",
            isActive: comeca("/educamanto/musicais"),
            isVisible: comercial,
          },
          {
            key: "educamanto-historico",
            label: "Histórico",
            href: "/educamanto/historico",
            isActive: exato("/educamanto/historico"),
            isVisible: educamantoUso,
          },
        ],
      },
      {
        // Feature 205: o canal de venda self-service é operado pelo Comercial (estava em Marketing).
        key: "loja-virtual",
        label: "Loja virtual",
        icon: <Video />,
        hint: "Chamadas ao vivo e vídeos gravados",
        tabs: [
          {
            key: "virtuais-campanhas",
            label: "Campanhas",
            href: "/virtuais/campanhas",
            isActive: comeca("/virtuais/campanhas"),
            isVisible: comercialInterno,
          },
          {
            // US5 da 205: o Casting acompanha daqui o que precisa ser gravado e entregue.
            key: "virtuais-producao",
            label: "Gravações",
            href: "/virtuais/producao",
            isActive: exato("/virtuais/producao"),
            isVisible: (user) =>
              notRevendedor(user) && hasRole(user, "COMERCIAL", "CASTING", "SUPERADMIN"),
          },
          {
            key: "virtuais-devolucoes",
            label: "Devoluções",
            href: "/virtuais/devolucoes",
            isActive: exato("/virtuais/devolucoes"),
            isVisible: comercialInterno,
          },
        ],
      },
      {
        // Superfície pública, fora da SPA interna: é o link que a Comercial manda para a cliente.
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
        key: "admin-catalogo",
        label: "Gerenciar catálogo",
        href: "/admin/catalogo",
        icon: <PenSquare />,
        hint: "Produtos, elenco, fichas e licença para anúncio",
        isActive: comeca("/admin/catalogo"),
        isVisible: (user) => notRevendedor(user) && superadmin(user),
      },
    ],
  },
  {
    label: "Elenco e produção",
    items: [
      {
        key: "talents",
        label: "Talentos",
        href: "/talents",
        icon: <Drama />,
        isActive: comeca("/talents"),
        isVisible: notRevendedor,
      },
      {
        key: "avaliacao-casting",
        label: "Avaliação de casting",
        href: "/casting/avaliacoes",
        icon: <ClipboardCheck />,
        isActive: exato("/casting/avaliacoes"),
        isVisible: notRevendedor,
      },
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
        // Feature 225 — ao lado das fichas de propósito: uma descreve o figurino pronto, a outra
        // acompanha o que ainda está sendo feito. São objetos diferentes e uso diário, por isso
        // NÃO viraram abas de um item só (367).
        //
        // 225f: um item só para os três tipos de pedido (produção, manutenção e compra). O recorte
        // por tipo é aba dentro da página, e a aba mora na URL (`?tipo=compra`).
        key: "figurinos-producao",
        label: "Produção e compras",
        href: "/figurinos/producao",
        icon: <Scissors />,
        hint: "Pedidos de produção, conserto e compra",
        isActive: (path) => path.startsWith("/figurinos/producao") || path.startsWith("/compras"),
        isVisible: notRevendedor,
      },
      {
        // Feature 200 — só para quem opera as impressões (Artista 3D) e o Superadmin.
        key: "impressao-3d",
        label: "Impressão 3D",
        icon: <Printer />,
        tabs: [
          { key: "3d-fila", label: "Fila", href: "/3d/fila", isActive: exato("/3d/fila"), isVisible: artista3d },
          { key: "3d-acervo", label: "Acervo", href: "/3d/acervo", isActive: exato("/3d/acervo"), isVisible: artista3d },
          // Feature 255 — as tags NFC embutidas nas peças entregues (luminárias).
          { key: "3d-tags", label: "Tags NFC", href: "/3d/tags", isActive: exato("/3d/tags"), isVisible: tagsNfc },
        ],
      },
    ],
  },
  {
    label: "Marketing",
    items: [
      {
        // Feature 204 — só para quem opera o marketing e o Superadmin.
        key: "marketing-modulo",
        label: "Marketing",
        icon: <Megaphone />,
        tabs: [
          { key: "marketing-painel", label: "Painel", href: "/marketing/painel", isActive: exato("/marketing/painel"), isVisible: marketing },
          { key: "marketing-metas", label: "Metas", href: "/marketing/metas", isActive: exato("/marketing/metas"), isVisible: marketing },
          // Feature 256 — histórico do auditor de marketing (exports da Meta/Google, reembolso).
          { key: "marketing-desempenho", label: "Desempenho", href: "/marketing/desempenho", isActive: exato("/marketing/desempenho"), isVisible: marketing },
          // Feature 345 — o que a rotina propõe (o Superadmin aprova) e o diário do porquê.
          { key: "marketing-decisoes", label: "Decisões", href: "/marketing/decisoes", isActive: exato("/marketing/decisoes"), isVisible: marketing },
          // Feature 345 — o que pode ir para anúncio (autoral × licenciado).
          // Feature 365: para o Superadmin a licença mora em "Gerenciar catálogo" (visão Licença).
          // Quem é só do Marketing não vê o gerenciador e segue com esta aba.
          { key: "marketing-temas", label: "Temas", href: "/marketing/temas", isActive: exato("/marketing/temas"), isVisible: (user) => marketing(user) && !superadmin(user) },
        ],
      },
      {
        // A revisão de mídia é etapa do marketing (feature 088). Segue visível para toda a equipe
        // interna: quem grava e quem aprova nem sempre é do marketing.
        key: "revisao",
        label: "Revisão",
        href: "/revisao",
        icon: <Clapperboard />,
        hint: "Espaços de revisão de mídia",
        isActive: comeca("/revisao"),
        isVisible: notRevendedor,
      },
    ],
  },
  {
    // Tudo o que é dinheiro num grupo só. A Comercial passa a ver este grupo (Gastos, Comissões e
    // PIX recebidos); o resto continua só do Financeiro e do Superadmin.
    label: "Financeiro",
    items: [
      {
        key: "gastos-modulo",
        label: "Gastos",
        icon: <Receipt />,
        tabs: [
          // Toda a equipe lança gasto extra; para quem não é do Financeiro o item abre direto aqui.
          { key: "gastos-extras", label: "Extras", href: "/gastos", isActive: exato("/gastos"), isVisible: notRevendedor },
          { key: "gastos-recorrentes", label: "Recorrentes", href: "/gastos/recorrentes", isActive: exato("/gastos/recorrentes"), isVisible: financeiro },
          // Feature 352: o cadastro que preenche o gasto extra; arrumar é do Financeiro.
          { key: "fornecedores", label: "Fornecedores", href: "/gastos/fornecedores", isActive: exato("/gastos/fornecedores"), isVisible: financeiro },
        ],
      },
      {
        key: "comissoes",
        label: "Comissões",
        href: "/financeiro/comissoes",
        icon: <DollarSign />,
        isActive: exato("/financeiro/comissoes"),
        isVisible: vendaOuResponsavel,
      },
      {
        // Feature 318: o "É esta?" do PIX lido do aviso do banco — Comercial, Financeiro e
        // Superadmin respondem (decisão do dono).
        key: "pix-recebidos",
        label: "PIX recebidos",
        href: "/pix",
        icon: <QrCode />,
        isActive: exato("/pix"),
        isVisible: vendaOuFinanceiro,
      },
      {
        key: "financeiro",
        label: "Painel financeiro",
        href: "/financeiro",
        icon: <Wallet />,
        isActive: exato("/financeiro"),
        isVisible: financeiro,
      },
      {
        // Feature 401: o valor fechado de cada pessoa é a outra metade da Planilha.
        key: "pagamentos-e-valores",
        label: "Pagamentos",
        icon: <WalletCards />,
        tabs: [
          {
            key: "pagamentos",
            label: "Planilha",
            href: "/financeiro/pagamentos",
            isActive: exato("/financeiro/pagamentos"),
            isVisible: financeiro,
          },
          {
            key: "valores-fechados",
            label: "Valores fechados",
            href: "/financeiro/valores-fechados",
            isActive: comeca("/financeiro/valores-fechados"),
            isVisible: financeiro,
          },
        ],
      },
      {
        // O Casting, que já vê cachê, só lê os valores fechados. Item próprio: "Pagamentos" no menu dele
        // prometeria a Planilha, que ele não abre.
        key: "valores-fechados-casting",
        label: "Valores fechados",
        href: "/financeiro/valores-fechados",
        icon: <WalletCards />,
        isActive: comeca("/financeiro/valores-fechados"),
        isVisible: soValoresFechados,
      },
      {
        // Feature 399: material perdido ou danificado pela equipe. Figurino e Casting registram,
        // o Superadmin aprova, o Financeiro recebe — por isso o item abre para os quatro.
        key: "cobrancas-de-material",
        label: "Cobranças de material",
        href: "/financeiro/cobrancas-de-material",
        icon: <PackageX />,
        isActive: exato("/financeiro/cobrancas-de-material"),
        isVisible: cobrancasDeMaterial,
      },
      {
        // Features 224 e 312: os cancelados saem da agenda e das listas e se veem aqui (devoluções
        // a pagar, retido do mês, pedido do Comercial esperando decisão). Era um item em Financeiro
        // para o Financeiro e outro em Sistema para o Superadmin; agora é um só, para os dois.
        key: "events-cancelamentos",
        label: "Cancelamentos",
        href: "/events/cancelamentos",
        icon: <Trash2 />,
        isActive: comeca("/events/cancelamentos"),
        isVisible: financeiro,
      },
    ],
  },
  {
    label: "Sistema",
    items: [
      {
        key: "admin-usuarios",
        label: "Usuários",
        href: "/admin/usuarios",
        icon: <UserCog />,
        isActive: comeca("/admin/usuarios"),
        isVisible: (user) => hasRole(user, "SUPERADMIN", "FINANCEIRO"),
      },
      {
        // Feature 363: jornada, ponto, ausências e férias da equipe.
        key: "rh-modulo",
        label: "RH",
        icon: <ContactRound />,
        tabs: [
          {
            key: "rh",
            label: "Equipe",
            href: "/rh",
            isActive: (path) => path.startsWith("/rh") && path !== "/rh/configuracao",
            isVisible: rh,
          },
          {
            key: "rh-configuracao",
            label: "Configuração",
            href: "/rh/configuracao",
            isActive: exato("/rh/configuracao"),
            isVisible: rh,
          },
        ],
      },
      {
        key: "admin-modulo",
        label: "Administração",
        icon: <Settings />,
        tabs: [
          {
            key: "admin-config",
            label: "Configurações",
            href: "/admin/configuracoes",
            // As páginas soltas de `/admin` (anúncio do portal, migrar arquivos, importar catálogo)
            // se abrem a partir das Configurações.
            isActive: (path) =>
              path.startsWith("/admin") &&
              !path.startsWith("/admin/usuarios") &&
              !path.startsWith("/admin/catalogo") &&
              !path.startsWith("/admin/desempenho") &&
              !path.startsWith("/admin/logs") &&
              !path.startsWith("/admin/sync"),
            isVisible: superadmin,
          },
          { key: "admin-desempenho", label: "Desempenho", href: "/admin/desempenho", isActive: comeca("/admin/desempenho"), isVisible: superadmin },
          { key: "admin-logs", label: "Logs", href: "/admin/logs", isActive: comeca("/admin/logs"), isVisible: superadmin },
          { key: "admin-sync", label: "Sincronização", href: "/admin/sync", isActive: comeca("/admin/sync"), isVisible: superadmin },
        ],
      },
    ],
  },
];

function abasVisiveis(item: NavItemConfig, user: AuthUser): NavTabConfig[] {
  return (item.tabs ?? []).filter((tab) => tab.isVisible(user));
}

function itemVisivel(item: NavItemConfig, user: AuthUser): boolean {
  if (item.tabs) return abasVisiveis(item, user).length > 0;
  return item.isVisible ? item.isVisible(user) : true;
}

function itemAtivo(item: NavItemConfig, pathname: string): boolean {
  if (item.tabs) return item.tabs.some((tab) => tab.isActive(pathname));
  return item.isActive ? item.isActive(pathname) : false;
}

/** Monta as seções visíveis para o usuário na rota atual (grupos vazios somem). */
export function buildNavSections(user: AuthUser, pathname: string): NavSectionData[] {
  return SECTIONS.map((section) => ({
    label: section.label,
    collapsible: Boolean(section.label),
    items: section.items
      // O item em destaque é desenhado pelo shell, acima dos grupos: aqui ele se repetiria.
      .filter((item) => !item.destaque && itemVisivel(item, user))
      .map((item) => ({
        key: item.key,
        label: item.label,
        // Item com abas leva à primeira que a pessoa vê (FR-004).
        href: item.tabs ? abasVisiveis(item, user)[0].href : (item.href ?? "/"),
        icon: item.icon,
        external: item.external,
        hint: item.hint,
        active: itemAtivo(item, pathname),
      })),
  })).filter((section) => section.items.length > 0);
}

export interface AbaDaPagina {
  key: string;
  label: string;
  href: string;
  active: boolean;
}

/**
 * Abas da página atual, para o shell desenhar acima do conteúdo. Só existe barra quando a pessoa
 * vê duas ou mais abas E o endereço é a raiz de uma delas: página de detalhe (ficha de cliente,
 * edição de musical) fica sem barra, com o item do menu marcado.
 */
export function abasDaPagina(
  user: AuthUser,
  pathname: string,
): { titulo: string; abas: AbaDaPagina[] } | null {
  for (const section of SECTIONS) {
    for (const item of section.items) {
      if (!item.tabs) continue;
      const visiveis = abasVisiveis(item, user);
      if (visiveis.length < 2) continue;
      if (!visiveis.some((tab) => tab.href === pathname)) continue;
      return {
        titulo: item.label,
        abas: visiveis.map((tab) => ({
          key: tab.key,
          label: tab.label,
          href: tab.href,
          active: tab.isActive(pathname),
        })),
      };
    }
  }
  return null;
}

/** O botão em destaque no alto do menu (a Agenda); `null` se a pessoa não vê o item. */
export function itemEmDestaque(
  user: AuthUser,
  pathname: string,
): { label: string; href: string; icon: ReactNode; active: boolean } | null {
  for (const section of SECTIONS) {
    for (const item of section.items) {
      if (!item.destaque || !itemVisivel(item, user)) continue;
      return {
        label: item.label,
        href: item.href ?? "/",
        icon: item.icon,
        active: itemAtivo(item, pathname),
      };
    }
  }
  return null;
}

/** O "+" de "Novo evento", para quem cria evento; `null` para os demais. */
export function acaoNovoEvento(
  user: AuthUser,
  pathname: string,
): { label: string; href: string; icon: ReactNode; active: boolean } | null {
  if (!NOVO_EVENTO.isVisible(user)) return null;
  return {
    label: NOVO_EVENTO.label,
    href: NOVO_EVENTO.href,
    icon: NOVO_EVENTO.icon,
    active: pathname === NOVO_EVENTO.href,
  };
}

/** Uma linha alcançável pelo menu: item simples, aba ("Item › Aba") ou o botão "Novo evento". */
export interface LinhaDoMenu extends NavItemData {
  /** O nome próprio da linha, sem o do item-mãe ("Histórico"). */
  rotulo: string;
}

/** Tudo o que a pessoa alcança pelo menu, achatado. É a base da busca e do verify. */
export function linhasDoMenu(user: AuthUser): LinhaDoMenu[] {
  const linhas: LinhaDoMenu[] = [];
  if (NOVO_EVENTO.isVisible(user)) {
    linhas.push({
      key: NOVO_EVENTO.key,
      label: NOVO_EVENTO.label,
      rotulo: NOVO_EVENTO.label,
      href: NOVO_EVENTO.href,
      icon: NOVO_EVENTO.icon,
    });
  }
  for (const section of SECTIONS) {
    for (const item of section.items) {
      if (!itemVisivel(item, user)) continue;
      if (!item.tabs) {
        linhas.push({
          key: item.key,
          label: item.label,
          rotulo: item.label,
          href: item.href ?? "/",
          icon: item.icon,
          external: item.external,
          hint: item.hint,
        });
        continue;
      }
      const visiveis = abasVisiveis(item, user);
      for (const tab of visiveis) {
        // Com uma aba só não há barra: a linha leva o nome do item ("Loja virtual").
        const sozinha = visiveis.length === 1;
        linhas.push({
          key: tab.key,
          label: sozinha ? item.label : `${item.label} › ${tab.label}`,
          rotulo: sozinha ? item.label : tab.label,
          href: tab.href,
          icon: item.icon,
        });
      }
    }
  }
  return linhas;
}

/** Endereços que a pessoa alcança pelo menu (itens, abas e o botão). */
export function enderecosDoMenu(user: AuthUser): string[] {
  return [...new Set(linhasDoMenu(user).map((linha) => linha.href))];
}

/** Minúsculas e sem acento: "Histórico" e "historico" são a mesma busca. */
export function normalizarBusca(texto: string): string {
  return texto
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .trim();
}

/** Uma tela achada pela busca, com a qualidade do acerto (0 igual … 3 contém; menor é melhor). */
export interface TelaAchada extends LinhaDoMenu {
  qualidade: number;
}

/**
 * O grupo "Telas" da busca geral (feature 395): procura o termo no nome de itens e abas que a
 * pessoa vê. Todas as palavras têm de aparecer, em qualquer ordem ("ponto meu" encontra "Meu
 * ponto"). A qualidade usa a MESMA escala do servidor (`app/busca/texto.py`), para os grupos do
 * navegador e do servidor se ordenarem juntos: 0 igual, 1 começa com, 2 uma palavra começa com,
 * 3 contém. Termo vazio não devolve nada.
 */
export function buscarTelas(user: AuthUser, termo: string): TelaAchada[] {
  const palavras = normalizarBusca(termo).split(/\s+/).filter(Boolean);
  if (palavras.length === 0) return [];
  const frase = palavras.join(" ");
  const achadas: TelaAchada[] = [];
  for (const linha of linhasDoMenu(user)) {
    const cheio = normalizarBusca(linha.label);
    if (!palavras.every((palavra) => cheio.includes(palavra))) continue;
    const curto = normalizarBusca(linha.rotulo);
    let qualidade = 3;
    if (curto === frase || cheio === frase) qualidade = 0;
    else if (curto.startsWith(frase)) qualidade = 1;
    else if (cheio.split(/[\s›]+/).some((parte) => parte.startsWith(palavras[0]))) qualidade = 2;
    achadas.push({ ...linha, qualidade });
  }
  // `sort` é estável: no empate vale a ordem do menu.
  return achadas.sort((a, b) => a.qualidade - b.qualidade);
}

/** A busca de telas sem a qualidade (nome da 367, mantido para quem já a usava). */
export function buscarNoMenu(user: AuthUser, termo: string): LinhaDoMenu[] {
  return buscarTelas(user, termo);
}

// ---------------------------------------------------------------------------------------------
// Feature 385 — barra de ícones embaixo, no celular.
// ---------------------------------------------------------------------------------------------

/**
 * O atalho do meio da barra, por papel. A ORDEM é a precedência: quem tem vários papéis fica com o
 * primeiro que vale para ele (Comercial + Casting → Novo evento). Decisão do dono em 10/12/2026:
 * ícones fixos mais um do papel. Ensaio fica sem atalho: o trabalho dele é a Agenda.
 */
const ATALHO_POR_PAPEL: ReadonlyArray<{ papel: string; key: string; label: string }> = [
  { papel: "SUPERADMIN", key: "novo-evento", label: "Novo" },
  { papel: "COMERCIAL", key: "novo-evento", label: "Novo" },
  { papel: "FINANCEIRO", key: "pagamentos", label: "Pagamentos" },
  { papel: "CASTING", key: "talents", label: "Talentos" },
  { papel: "FIGURINO", key: "figurinos", label: "Figurinos" },
  { papel: "MARKETING", key: "marketing-painel", label: "Marketing" },
  { papel: "ARTISTA_3D", key: "3d-fila", label: "Impressão" },
  { papel: "REVENDEDOR_EDUCAMANTO", key: "educamanto", label: "EducaManto" },
];

/** A regra de "aceso" de uma linha do menu (item ou aba), achada pela chave. */
function ativoPorChave(key: string): Ativo | null {
  if (key === NOVO_EVENTO.key) return (path) => path === NOVO_EVENTO.href;
  for (const section of SECTIONS) {
    for (const item of section.items) {
      if (item.key === key) return (path) => itemAtivo(item, path);
      const tab = item.tabs?.find((t) => t.key === key);
      if (tab) return tab.isActive;
    }
  }
  return null;
}

/**
 * O atalho do papel da pessoa, ou `null`. Só vale o que o menu de hoje já mostra a ela (FR-004): a
 * barra nunca abre o que o menu esconde.
 */
export function atalhoDoPapel(user: AuthUser): { key: string; label: string; href: string } | null {
  const papeis = effectiveRoles(user);
  const linhas = linhasDoMenu(user);
  for (const regra of ATALHO_POR_PAPEL) {
    if (!papeis.includes(regra.papel)) continue;
    const linha = linhas.find((l) => l.key === regra.key);
    if (linha) return { key: regra.key, label: regra.label, href: linha.href };
  }
  return null;
}

export type AcaoDaBarra = "buscar" | "mais";

/** Um item da barra, sem ícone: o shell põe o ícone pela chave (e o verify empacota sem React). */
export interface ItemDaBarraDoMenu {
  key: string;
  label: string;
  href?: string;
  acao?: AcaoDaBarra;
  active: boolean;
}

/**
 * Os itens da barra do celular, na ordem Início, Agenda, atalho do papel, Buscar e Mais. Quem o
 * menu não mostra some sem deixar buraco. O Mais acende quando a página só está nele.
 */
export function barraDoCelular(user: AuthUser, pathname: string): ItemDaBarraDoMenu[] {
  const chaves = new Set(linhasDoMenu(user).map((l) => l.key));
  const itens: ItemDaBarraDoMenu[] = [];
  const fixo = (key: string, label: string, href: string) => {
    if (!chaves.has(key)) return;
    itens.push({ key, label, href, active: ativoPorChave(key)?.(pathname) ?? false });
  };
  fixo("home", "Início", "/");
  fixo("agenda", "Agenda", "/agenda");
  const atalho = atalhoDoPapel(user);
  if (atalho) {
    itens.push({ ...atalho, active: ativoPorChave(atalho.key)?.(pathname) ?? false });
  }
  const algumAceso = itens.some((item) => item.active);
  itens.push({ key: "buscar", label: "Buscar", acao: "buscar", active: false });
  itens.push({ key: "mais", label: "Mais", acao: "mais", active: !algumAceso });
  return itens;
}

/** O nome da tela atual para a barra de cima do celular ("Manto" quando nada do menu acende). */
export function tituloDaPagina(user: AuthUser, pathname: string): string {
  if (acaoNovoEvento(user, pathname)?.active) return NOVO_EVENTO.label;
  for (const section of SECTIONS) {
    for (const item of section.items) {
      if (itemVisivel(item, user) && itemAtivo(item, pathname)) return item.label;
    }
  }
  return "Manto";
}
