import { useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import {
  Badge,
  Button,
  PageHeader,
  Skeleton,
  Tabs,
  TabsContent,
  TabsList,
  TabsTrigger,
} from "@manto/ui";
import { AusenciaItem } from "../components/Ponto/AusenciaItem";
import { EspelhoDoMes } from "../components/Ponto/EspelhoDoMes";
import { SemanaCard } from "../components/Ponto/SemanaCard";
import { ERRO, INPUT, LABEL } from "../components/Ponto/campos";
import { ROTULO_DA_BATIDA, ROTULO_DA_RECUSA, diaMesAno, horas, metros } from "../components/Ponto/formatos";
import { DecidirModal } from "../components/Rh/DecidirModal";
import { FeriasDaPessoa } from "../components/Rh/FeriasDaPessoa";
import { FichaDeArtista } from "../components/Rh/FichaDeArtista";
import { JornadaForm } from "../components/Rh/JornadaForm";
import {
  JustificativasDaBatida,
  ROTULO_FORA_DO_HORARIO,
  textoDaRevista,
} from "../components/Rh/JustificativasDaBatida";
import { LancarFolga } from "../components/Rh/LancarFolga";
import { LancarMarcacaoModal } from "../components/Rh/LancarMarcacaoModal";
import { hojeYmd } from "../lib/horaLocal";
import { erroDoCampo, mensagemDoErro, type Ausencia, type Marcacao } from "../lib/ponto";
import {
  useAnularMarcacao,
  useAusenciasDaPessoa,
  useDecidirAusencia,
  useEncerrarJornada,
  useLancarFerias,
  useManterFalta,
  useMarcarRevista,
  usePessoa,
  usePontoDaPessoa,
  type DiaDoRh,
  type Jornada,
  type PessoaDetalhe,
} from "../lib/rh";

const ABAS = ["jornada", "ponto", "ausencias", "ferias"] as const;
type Aba = (typeof ABAS)[number];
const CARTAO = "space-y-3 rounded-xl border border-line bg-panel p-4";
const ACAO = "h-11";
const ABA = "min-h-11 shrink-0";

// ── Jornada ─────────────────────────────────────────────────────────────────────────────────────

function EncerrarJornada({ jornada }: { jornada: Jornada }) {
  const encerrar = useEncerrarJornada();
  const [aberto, setAberto] = useState(false);
  const [fim, setFim] = useState(hojeYmd());
  if (!aberto) {
    return (
      <Button variant="ghost" size="sm" className={ACAO} onClick={() => setAberto(true)}>
        Encerrar jornada
      </Button>
    );
  }
  return (
    <div className="space-y-2 rounded-md bg-surface-2 p-3">
      <p className="text-sm text-ink">
        A pessoa deixa de bater o ponto depois do último dia. O histórico fica.
      </p>
      <div className="max-w-xs">
        <label className={LABEL} htmlFor="jornada-fim">Último dia da jornada</label>
        <input id="jornada-fim" type="date" className={INPUT} value={fim} min={jornada.inicio_em}
          onChange={(e) => setFim(e.target.value)} />
        {erroDoCampo(encerrar.error, "fim_em") && <p className={ERRO}>{erroDoCampo(encerrar.error, "fim_em")}</p>}
      </div>
      <div className="flex flex-wrap gap-2">
        <Button size="sm" className={ACAO} loading={encerrar.isPending}
          onClick={() => encerrar.mutate({ jornadaId: jornada.id, fim_em: fim }, { onSuccess: () => setAberto(false) })}>
          Encerrar jornada
        </Button>
        <Button size="sm" variant="outline" className={ACAO} onClick={() => setAberto(false)}>Cancelar</Button>
      </div>
    </div>
  );
}

function AbaJornada({ detalhe }: { detalhe: PessoaDetalhe }) {
  const vigente = detalhe.jornadas.find((j) => j.fim_em === null) ?? null;
  const [editando, setEditando] = useState(false);
  return (
    <div className="space-y-4">
      <section className={CARTAO} aria-label="Jornada">
        <h2 className="text-sm font-semibold text-ink">Jornada</h2>
        {vigente ? (
          <div className="space-y-1">
            <p className="text-base font-medium text-ink">{vigente.resumo}</p>
            <p className="text-sm text-muted">
              {horas(vigente.carga_semanal_min)} por semana, desde {diaMesAno(vigente.inicio_em)}.
            </p>
          </div>
        ) : (
          <p className="text-sm text-muted">
            Nenhuma jornada vigente. Sem jornada, a pessoa não vê o ponto.
          </p>
        )}
        {editando ? (
          <JornadaForm pessoaId={detalhe.pessoa.id} vigente={vigente} onSalva={() => setEditando(false)} />
        ) : (
          <div className="flex flex-wrap gap-2">
            <Button variant="outline" onClick={() => setEditando(true)}>
              {vigente ? "Alterar jornada" : "Cadastrar jornada"}
            </Button>
            {vigente && <EncerrarJornada jornada={vigente} />}
          </div>
        )}
        {detalhe.jornadas.length > 1 && (
          <ul className="divide-y divide-line border-t border-line">
            {detalhe.jornadas.filter((j) => j.fim_em !== null).map((j) => (
              <li key={j.id} className="py-2 text-sm text-muted">
                {j.resumo} · de {diaMesAno(j.inicio_em)} a {diaMesAno(j.fim_em)}
              </li>
            ))}
          </ul>
        )}
      </section>
      <section className={CARTAO} aria-label="Ficha de artista">
        <div className="space-y-1">
          <h2 className="text-sm font-semibold text-ink">Ficha de artista</h2>
          <p className="text-sm text-muted">
            Para quem é da equipe e também trabalha em evento: ligada, a pessoa pode bater o ponto no
            local do evento em que está escalada.
          </p>
        </div>
        <FichaDeArtista detalhe={detalhe} />
      </section>
    </div>
  );
}

// ── Ponto do mês ────────────────────────────────────────────────────────────────────────────────

function AcoesDoDia({ dia, pessoaId, onLancar }: { dia: DiaDoRh; pessoaId: number; onLancar: () => void }) {
  const manter = useManterFalta();
  const descontar = useLancarFerias();
  const revista = useMarcarRevista();
  const passado = dia.dia <= hojeYmd();
  const faltaPendente = dia.pendencias.includes("dia_sem_batida");
  const eFalta = dia.situacao === "falta";
  const erro = mensagemDoErro(manter.error ?? descontar.error ?? revista.error);
  return (
    <div className="space-y-1.5">
      {dia.tentativas.length > 0 && (
        <ul className="space-y-0.5 text-xs text-muted">
          {dia.tentativas.map((t, indice) => (
            <li key={indice}>
              Tentativa recusada às {t.hora} ({ROTULO_DA_BATIDA[t.tipo].toLowerCase()}):{" "}
              {ROTULO_DA_RECUSA[t.motivo_recusa] ?? t.motivo_recusa}
              {t.distancia_m !== null && `, a ${metros(t.distancia_m)}`}
            </li>
          ))}
        </ul>
      )}
      {dia.anuladas.length > 0 && (
        <ul className="space-y-0.5 text-xs text-muted">
          {dia.anuladas.map((m) => (
            <li key={m.id} className="line-through decoration-muted">
              {ROTULO_DA_BATIDA[m.tipo]} {m.hora}
              <span className="no-underline"> · anulada{m.anulada?.motivo ? `: ${m.anulada.motivo}` : ""}</span>
            </li>
          ))}
        </ul>
      )}
      {dia.rever && (
        <p className="text-xs font-medium text-gold-ink">
          {dia.rever.motivo === "fora_do_horario" ? ROTULO_FORA_DO_HORARIO : "Há batida a rever neste dia."}
        </p>
      )}
      {dia.rever && (
        <JustificativasDaBatida justificativas={dia.rever.justificativas} compacto semTexto />
      )}
      {passado && (
        <div className="flex flex-wrap gap-2 pt-1">
          <Button size="sm" variant="outline" className={ACAO} onClick={onLancar}>Lançar batida</Button>
          {faltaPendente && (
            <Button size="sm" variant="outline" className={ACAO} loading={manter.isPending}
              onClick={() => manter.mutate({ pessoaId, dia: dia.dia })}>
              Manter como falta
            </Button>
          )}
          {eFalta && !dia.falta_descontada && (
            <Button size="sm" variant="outline" className={ACAO} loading={descontar.isPending}
              onClick={() => descontar.mutate({ pessoaId, tipo: "falta", dia: dia.dia })}>
              Descontar das férias
            </Button>
          )}
          {dia.rever && (
            <Button size="sm" variant="outline" className={ACAO} loading={revista.isPending}
              onClick={() => dia.rever && revista.mutate(dia.rever.marcacao_ids)}>
              {textoDaRevista(dia.rever.motivo)}
            </Button>
          )}
        </div>
      )}
      {erro && <p className="text-sm text-red" role="alert">{erro}</p>}
    </div>
  );
}

function AbaPonto({ detalhe, mesInicial }: { detalhe: PessoaDetalhe; mesInicial?: string }) {
  const pessoaId = detalhe.pessoa.id;
  const [mes, setMes] = useState<string | undefined>(mesInicial);
  const query = usePontoDaPessoa(pessoaId, mes);
  const anular = useAnularMarcacao();
  const [lancando, setLancando] = useState<string | null>(null);
  const [anulando, setAnulando] = useState<Marcacao | null>(null);

  if (query.isLoading) return <Skeleton className="h-64 w-full" />;
  if (query.isError || !query.data) {
    return (
      <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
        Não foi possível carregar o ponto. Tente novamente.
      </p>
    );
  }
  const { mes: dadosDoMes, semana } = query.data;
  const porDia = new Map(dadosDoMes.dias.map((d) => [d.dia, d]));

  return (
    <div className="space-y-4">
      <div className="grid gap-4 sm:grid-cols-2">
        <SemanaCard titulo="Esta semana" resumo={semana} />
        <SemanaCard titulo="No mês" resumo={dadosDoMes} />
      </div>
      <EspelhoDoMes
        mes={dadosDoMes.ref}
        dias={dadosDoMes.dias}
        onMudarMes={setMes}
        extra={(dia) => {
          const doRh = porDia.get(dia.dia);
          return doRh ? (
            <AcoesDoDia dia={doRh} pessoaId={pessoaId} onLancar={() => setLancando(dia.dia)} />
          ) : null;
        }}
        acaoDaMarcacao={(marcacao) => (
          <Button variant="ghost" size="sm" className="h-11 shrink-0" onClick={() => setAnulando(marcacao)}>
            Anular
          </Button>
        )}
      />
      <LancarMarcacaoModal
        open={lancando !== null}
        pessoaId={pessoaId}
        pessoaNome={detalhe.pessoa.nome}
        inicial={lancando ? { dia: lancando } : undefined}
        onClose={() => setLancando(null)}
      />
      <DecidirModal
        open={anulando !== null}
        titulo={anulando ? `Anular ${ROTULO_DA_BATIDA[anulando.tipo].toLowerCase()} das ${anulando.hora}` : "Anular batida"}
        rotulo="Motivo da anulação (fica no registro)"
        confirmar="Anular batida"
        pending={anular.isPending}
        erroDoMotivo={erroDoCampo(anular.error, "motivo")}
        erro={mensagemDoErro(anular.error)}
        onClose={() => setAnulando(null)}
        onConfirmar={(motivo) =>
          anulando && anular.mutate({ marcacaoId: anulando.id, motivo }, { onSuccess: () => setAnulando(null) })
        }
      />
    </div>
  );
}

// ── Ausências ───────────────────────────────────────────────────────────────────────────────────

function AusenciaDoRh({ ausencia }: { ausencia: Ausencia }) {
  const decidir = useDecidirAusencia();
  const [recusando, setRecusando] = useState(false);
  return (
    <AusenciaItem
      ausencia={ausencia}
      acoes={
        ausencia.situacao === "a_decidir" ? (
          <>
            <Button size="sm" className={ACAO} loading={decidir.isPending && !recusando}
              onClick={() => decidir.mutate({ ausenciaId: ausencia.id, aceitar: true })}>
              Aceitar
            </Button>
            <Button size="sm" variant="outline" className={ACAO} onClick={() => setRecusando(true)}>
              Recusar
            </Button>
            {decidir.isError && !recusando && (
              <p className="w-full text-sm text-red" role="alert">{mensagemDoErro(decidir.error)}</p>
            )}
            <DecidirModal
              open={recusando}
              titulo="Recusar ausência"
              rotulo="Motivo da recusa (a pessoa recebe este texto)"
              confirmar="Recusar ausência"
              pending={decidir.isPending}
              erroDoMotivo={erroDoCampo(decidir.error, "motivo")}
              erro={mensagemDoErro(decidir.error)}
              onClose={() => setRecusando(false)}
              onConfirmar={(motivo) =>
                decidir.mutate(
                  { ausenciaId: ausencia.id, aceitar: false, motivo },
                  { onSuccess: () => setRecusando(false) },
                )
              }
            />
          </>
        ) : undefined
      }
    />
  );
}

function AbaAusencias({ pessoaId }: { pessoaId: number }) {
  const query = useAusenciasDaPessoa(pessoaId);
  const lista = query.data?.ausencias ?? [];
  return (
    <div className="space-y-4">
      <LancarFolga pessoaId={pessoaId} />
      <section className="rounded-xl border border-line bg-panel" aria-label="Ausências">
        {query.isLoading && <Skeleton className="m-3 h-20" />}
        {query.isError && (
          <p className="p-3 text-sm text-red" role="alert">Não foi possível carregar as ausências. Tente novamente.</p>
        )}
        {query.isSuccess && lista.length === 0 && (
          <p className="p-4 text-sm text-muted">Nenhuma ausência registrada ainda.</p>
        )}
        {lista.length > 0 && (
          <ul className="divide-y divide-line">
            {lista.map((a) => <AusenciaDoRh key={a.id} ausencia={a} />)}
          </ul>
        )}
      </section>
    </div>
  );
}

// ── A página ────────────────────────────────────────────────────────────────────────────────────

/**
 * Uma pessoa da equipe vista pelo RH: jornada e ficha de artista, o ponto do mês (com as tentativas
 * recusadas e as correções), as ausências e as férias.
 */
export function RhPessoaPage() {
  const { id } = useParams();
  const pessoaId = Number(id);
  const [busca] = useSearchParams();
  const pedida = busca.get("aba") as Aba | null;
  const aba: Aba = pedida && ABAS.includes(pedida) ? pedida : "jornada";
  const query = usePessoa(pessoaId);
  const detalhe = query.data;

  return (
    <div className="mx-auto w-full max-w-3xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title={detalhe?.pessoa.nome ?? "Pessoa"}
        className="mb-0"
        breadcrumbs={[{ label: "RH", href: "/rh" }, { label: detalhe?.pessoa.nome ?? "Pessoa" }]}
        renderCrumb={(crumb, className) => (
          <Link to={crumb.href ?? "/rh"} className={className}>{crumb.label}</Link>
        )}
        actions={detalhe && !detalhe.pessoa.tem_acesso ? <Badge tone="gold">Sem acesso ao sistema</Badge> : undefined}
      />
      {query.isLoading && <Skeleton className="h-48 w-full" />}
      {query.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar a pessoa. Tente novamente.
        </div>
      )}
      {detalhe && (
        // `key`: chegar por um link com outra aba (das pendências) precisa reabrir na aba pedida.
        <Tabs key={aba} defaultValue={aba}>
          {/* 44 px de altura e rolagem própria: quatro abas não cabem lado a lado em 320 px. */}
          <TabsList className="h-auto max-w-full overflow-x-auto">
            <TabsTrigger className={ABA} value="jornada">Jornada</TabsTrigger>
            <TabsTrigger className={ABA} value="ponto">Ponto do mês</TabsTrigger>
            <TabsTrigger className={ABA} value="ausencias">Ausências</TabsTrigger>
            <TabsTrigger className={ABA} value="ferias">Férias</TabsTrigger>
          </TabsList>
          <TabsContent value="jornada"><AbaJornada detalhe={detalhe} /></TabsContent>
          <TabsContent value="ponto">
            <AbaPonto detalhe={detalhe} mesInicial={busca.get("mes") ?? undefined} />
          </TabsContent>
          <TabsContent value="ausencias"><AbaAusencias pessoaId={pessoaId} /></TabsContent>
          <TabsContent value="ferias"><FeriasDaPessoa detalhe={detalhe} /></TabsContent>
        </Tabs>
      )}
    </div>
  );
}
