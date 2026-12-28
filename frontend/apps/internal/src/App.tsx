import { BrowserRouter, Navigate, Route, Routes, useParams } from "react-router-dom";
import { RequireAuth } from "./components/RequireAuth";
import { isRevendedorOnly, useCurrentUser } from "./lib/useAuth";
import { AppShell } from "./components/AppShell";
import { ArquivoViewerProvider } from "./components/ArquivoViewer";
import { RolarAoTopoEmNovaPagina } from "./lib/navegacao";
import { LoginPage } from "./pages/LoginPage";
import { DashboardPage } from "./pages/DashboardPage";
import { AgendaPage } from "./pages/AgendaPage";
import { EventDetailPage } from "./pages/EventDetailPage";
import { EventCreatePage } from "./pages/EventCreatePage";
import { EventEditPage } from "./pages/EventEditPage";
import { EventosCancelamentosPage } from "./pages/EventosCancelamentosPage";
import { TalentsListPage } from "./pages/TalentsListPage";
import { TalentDetailPage } from "./pages/TalentDetailPage";
import { FigurinoListPage } from "./pages/FigurinoListPage";
import { FigurinoFormPage } from "./pages/FigurinoFormPage";
import { FigurinoProducaoListPage } from "./pages/FigurinoProducaoListPage";
import { FigurinoProducaoDetailPage } from "./pages/FigurinoProducaoDetailPage";
import { VendasPipelinePage } from "./pages/VendasPipelinePage";
import { FinanceiroDashboardPage } from "./pages/FinanceiroDashboardPage";
import { ComissoesPage } from "./pages/ComissoesPage";
import { PixRecebidosPage } from "./pages/PixRecebidosPage";
import { ConversasPage } from "./pages/ConversasPage";
import { FunilPage } from "./pages/FunilPage";
import { PagamentosPage } from "./pages/PagamentosPage";
import { CobrancasMaterialPage } from "./pages/CobrancasMaterialPage";
import { ValorFechadoPage } from "./pages/ValorFechadoPage";
import { ValoresFechadosPage } from "./pages/ValoresFechadosPage";
import { ClientsListPage } from "./pages/ClientsListPage";
import { CreditosPage } from "./pages/CreditosPage";
import { ClientDetailPage } from "./pages/ClientDetailPage";
import { ClientFeedbackPage } from "./pages/ClientFeedbackPage";
import { AniversariosPage } from "./pages/AniversariosPage";
import { ParceirosPage } from "./pages/ParceirosPage";
import { PosEventoPage } from "./pages/PosEventoPage";
import { RhDashboardPage } from "./pages/RhDashboardPage";
import { RhPessoaPage } from "./pages/RhPessoaPage";
import { RhConfiguracaoPage } from "./pages/RhConfiguracaoPage";
import { MeuPontoPage } from "./pages/MeuPontoPage";
import { AdminUsersListPage } from "./pages/AdminUsersListPage";
import { AdminUserCreatePage } from "./pages/AdminUserCreatePage";
import { AdminUserEditPage } from "./pages/AdminUserEditPage";
import { AdminSettingsPage } from "./pages/AdminSettingsPage";
import { AdminLogsPage } from "./pages/AdminLogsPage";
import { AdminDesempenhoPage } from "./pages/AdminDesempenhoPage";
import { AdminSyncPage } from "./pages/AdminSyncPage";
import { AdminPortalAnnouncementPage } from "./pages/AdminPortalAnnouncementPage";
import { AdminMigrarArquivosPage } from "./pages/AdminMigrarArquivosPage";
import { AdminImportarCatalogoPage } from "./pages/AdminImportarCatalogoPage";
import { AdminCatalogoListPage } from "./pages/AdminCatalogoListPage";
import { AdminCatalogoFormPage } from "./pages/AdminCatalogoFormPage";
import { CatalogoConferenciaPage } from "./pages/CatalogoConferenciaPage";
import { CatalogoConferenciaItemPage } from "./pages/CatalogoConferenciaItemPage";
import { RevisaoListPage } from "./pages/RevisaoListPage";
import { RevisaoSpaceCreatePage } from "./pages/RevisaoSpaceCreatePage";
import { RevisaoSpacePage } from "./pages/RevisaoSpacePage";
import { RevisaoAssetPage } from "./pages/RevisaoAssetPage";
import { EducaMantoCalculadoraPage } from "./pages/EducaMantoCalculadoraPage";
import { EducaMantoMusicaisPage } from "./pages/EducaMantoMusicaisPage";
import { EducaMantoMusicalFormPage } from "./pages/EducaMantoMusicalFormPage";
import { EducaMantoHistoricoPage } from "./pages/EducaMantoHistoricoPage";
import { GastosExtrasPage } from "./pages/GastosExtrasPage";
import { GastosRecorrentesPage } from "./pages/GastosRecorrentesPage";
import { FornecedoresPage } from "./pages/FornecedoresPage";
import { OrcamentoCalculadoraPage } from "./pages/OrcamentoCalculadoraPage";
import { OrcamentoConfigPrecosPage } from "./pages/OrcamentoConfigPrecosPage";
import { OrcamentoHistoricoPage } from "./pages/OrcamentoHistoricoPage";
import { OrcamentoResultadoPage } from "./pages/OrcamentoResultadoPage";
import { AvaliacaoCastingPage } from "./pages/AvaliacaoCastingPage";
import { FormulariosAdminPage } from "./pages/FormulariosAdminPage";
import { NotificacoesPage } from "./pages/NotificacoesPage";
import { Acervo3DPage } from "./pages/Acervo3DPage";
import { Fila3DPage } from "./pages/Fila3DPage";
import { Tags3DPage } from "./pages/Tags3DPage";
import { MarketingPainelPage } from "./pages/MarketingPainelPage";
import { VirtuaisCampanhasPage } from "./pages/VirtuaisCampanhasPage";
import { VirtuaisCampanhaFormPage } from "./pages/VirtuaisCampanhaFormPage";
import { VirtuaisDevolucoesPage } from "./pages/VirtuaisDevolucoesPage";
import { FilaProducaoMidiaPage } from "./pages/FilaProducaoMidiaPage";
import { MarketingMetasPage } from "./pages/MarketingMetasPage";
import { MarketingDesempenhoPage } from "./pages/MarketingDesempenhoPage";
import { MarketingDecisoesPage } from "./pages/MarketingDecisoesPage";
import { MarketingTemasPage } from "./pages/MarketingTemasPage";

/** Rota antiga `/talents/:id/edit` — redireciona para o modo edição unificado (feature 180). */
function TalentEditRedirect() {
  const { id } = useParams<{ id: string }>();
  return <Navigate to={`/talents/${id}?edit=1`} replace />;
}

/**
 * A Home não faz parte do perfil do Revendedor EducaManto (feature 078) — o servidor recusa os
 * dados dela. Além do destino pós-login, isto cobre quem chega em "/" por favorito ou clicando na
 * marca no topo: em vez de um painel vazio de erro, cai na Agenda.
 */
function HomeOuAgenda() {
  const { data, isLoading } = useCurrentUser();
  if (isLoading) return null;
  return isRevendedorOnly(data) ? <Navigate to="/agenda" replace /> : <DashboardPage />;
}

export function App() {
  return (
    <BrowserRouter>
      {/* Antes das rotas de propósito: o "ir ao topo" roda antes das telas que rolam até um
          item ao abrir (feature 320). */}
      <RolarAoTopoEmNovaPagina />
      <ArquivoViewerProvider>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          {/* Layout route (feature 173): todas as rotas autenticadas dentro do shell. */}
          <Route
            element={
              <RequireAuth>
                <AppShell />
              </RequireAuth>
            }
          >
            <Route path="/" element={<HomeOuAgenda />} />
            <Route path="/agenda" element={<AgendaPage />} />
            <Route path="/events/new" element={<EventCreatePage />} />
            {/* Declarada ANTES de `/events/:id` — `:id` casaria com "cancelamentos". */}
            <Route path="/events/cancelamentos" element={<EventosCancelamentosPage />} />
            <Route path="/events/:id/edit" element={<EventEditPage />} />
            <Route path="/events/:id" element={<EventDetailPage />} />
            <Route path="/talents" element={<TalentsListPage />} />
            <Route path="/casting/avaliacoes" element={<AvaliacaoCastingPage />} />
            <Route path="/formularios" element={<FormulariosAdminPage />} />
            {/* Acessível pelo sino, sem item de menu (feature 272). */}
            <Route path="/notificacoes" element={<NotificacoesPage />} />
            <Route path="/talents/:id" element={<TalentDetailPage />} />
            <Route path="/talents/:id/edit" element={<TalentEditRedirect />} />
            <Route path="/3d/acervo" element={<Acervo3DPage />} />
            <Route path="/3d/fila" element={<Fila3DPage />} />
            <Route path="/3d/tags" element={<Tags3DPage />} />
            <Route path="/virtuais/campanhas" element={<VirtuaisCampanhasPage />} />
            <Route path="/virtuais/campanhas/:id" element={<VirtuaisCampanhaFormPage />} />
            <Route path="/virtuais/devolucoes" element={<VirtuaisDevolucoesPage />} />
            <Route path="/virtuais/producao" element={<FilaProducaoMidiaPage />} />
            <Route path="/marketing/painel" element={<MarketingPainelPage />} />
            <Route path="/marketing/metas" element={<MarketingMetasPage />} />
            <Route path="/marketing/desempenho" element={<MarketingDesempenhoPage />} />
            <Route path="/marketing/decisoes" element={<MarketingDecisoesPage />} />
            <Route path="/marketing/temas" element={<MarketingTemasPage />} />
            <Route path="/figurinos" element={<FigurinoListPage />} />
            {/* Declaradas ANTES das dinâmicas: "/figurinos/producao/12" não pode cair em
                "/figurinos/:id/edit" (mesmo cuidado que "/events/cancelamentos" exigiu na 224). */}
            <Route path="/figurinos/producao" element={<FigurinoProducaoListPage />} />
            <Route path="/figurinos/producao/:id" element={<FigurinoProducaoDetailPage />} />
            {/* 225f — `/compras` teve item de menu próprio por um dia; virou aba da mesma tela.
                O redirect fica porque a rota já circulou em links e favoritos, e porque é ele que
                mantém "abrir direto nas compras" possível a partir de qualquer lugar. */}
            <Route path="/compras" element={<Navigate to="/figurinos/producao?tipo=compra" replace />} />
            <Route path="/figurinos/new" element={<FigurinoFormPage />} />
            <Route path="/figurinos/:id/edit" element={<FigurinoFormPage />} />
            <Route path="/vendas" element={<VendasPipelinePage />} />
            <Route path="/financeiro" element={<FinanceiroDashboardPage />} />
            <Route path="/financeiro/comissoes" element={<ComissoesPage />} />
            <Route path="/financeiro/pagamentos" element={<PagamentosPage />} />
            <Route path="/financeiro/valores-fechados" element={<ValoresFechadosPage />} />
            <Route path="/financeiro/valores-fechados/:pacoteId" element={<ValorFechadoPage />} />
            <Route path="/financeiro/cobrancas-de-material" element={<CobrancasMaterialPage />} />
            <Route path="/pix" element={<PixRecebidosPage />} />
            <Route path="/conversas" element={<ConversasPage />} />
            <Route path="/funil" element={<FunilPage />} />
            <Route path="/gastos" element={<GastosExtrasPage />} />
            <Route path="/gastos/recorrentes" element={<GastosRecorrentesPage />} />
            <Route path="/gastos/fornecedores" element={<FornecedoresPage />} />
            <Route path="/orcamento" element={<OrcamentoCalculadoraPage />} />
            <Route path="/orcamento/historico" element={<OrcamentoHistoricoPage />} />
            <Route path="/orcamento/configuracoes" element={<OrcamentoConfigPrecosPage />} />
            {/* Depois das rotas fixas: `/orcamento/:id` casaria "historico" e "configuracoes". */}
            <Route path="/orcamento/:id" element={<OrcamentoResultadoPage />} />
            <Route path="/educamanto" element={<EducaMantoCalculadoraPage />} />
            <Route path="/educamanto/musicais" element={<EducaMantoMusicaisPage />} />
            <Route path="/educamanto/musicais/novo" element={<EducaMantoMusicalFormPage />} />
            <Route path="/educamanto/musicais/:id/editar" element={<EducaMantoMusicalFormPage />} />
            <Route path="/educamanto/historico" element={<EducaMantoHistoricoPage />} />
            <Route path="/clientes" element={<ClientsListPage />} />
            <Route path="/clientes/avaliacoes" element={<ClientFeedbackPage />} />
            <Route path="/clientes/pos-evento" element={<PosEventoPage />} />
            <Route path="/clientes/aniversarios" element={<AniversariosPage />} />
            <Route path="/clientes/parceiros" element={<ParceirosPage />} />
            <Route path="/clientes/creditos" element={<CreditosPage />} />
            <Route path="/clientes/:id" element={<ClientDetailPage />} />
            <Route path="/ponto" element={<MeuPontoPage />} />
            <Route path="/rh" element={<RhDashboardPage />} />
            <Route path="/rh/configuracao" element={<RhConfiguracaoPage />} />
            <Route path="/rh/pessoas/:id" element={<RhPessoaPage />} />
            <Route path="/admin/usuarios" element={<AdminUsersListPage />} />
            <Route path="/admin/usuarios/novo" element={<AdminUserCreatePage />} />
            <Route path="/admin/usuarios/:id" element={<AdminUserEditPage />} />
            <Route path="/admin/configuracoes" element={<AdminSettingsPage />} />
            <Route path="/admin/logs" element={<AdminLogsPage />} />
            <Route path="/admin/desempenho" element={<AdminDesempenhoPage />} />
            <Route path="/admin/sync" element={<AdminSyncPage />} />
            <Route path="/admin/anuncio-portal" element={<AdminPortalAnnouncementPage />} />
            <Route path="/admin/migrar-arquivos" element={<AdminMigrarArquivosPage />} />
            <Route path="/admin/importar-catalogo" element={<AdminImportarCatalogoPage />} />
            <Route path="/admin/catalogo" element={<AdminCatalogoListPage />} />
            <Route path="/admin/catalogo/novo" element={<AdminCatalogoFormPage />} />
            <Route path="/admin/catalogo/:id/editar" element={<AdminCatalogoFormPage />} />
            <Route path="/admin/catalogo/conferencia" element={<CatalogoConferenciaPage />} />
            <Route path="/admin/catalogo/conferencia/:itemId" element={<CatalogoConferenciaItemPage />} />
            <Route path="/revisao" element={<RevisaoListPage />} />
            <Route path="/revisao/novo" element={<RevisaoSpaceCreatePage />} />
            <Route path="/revisao/:id" element={<RevisaoSpacePage />} />
            <Route path="/revisao/:spaceId/asset/:assetId" element={<RevisaoAssetPage />} />
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </ArquivoViewerProvider>
    </BrowserRouter>
  );
}
