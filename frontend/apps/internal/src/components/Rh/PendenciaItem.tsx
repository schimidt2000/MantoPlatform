import { useState } from "react";
import { Link } from "react-router-dom";
import { Button } from "@manto/ui";
import { AusenciaItem } from "../Ponto/AusenciaItem";
import {
  ROTULO_DA_BATIDA,
  ROTULO_DA_PENDENCIA_DO_DIA,
  ROTULO_DA_RECUSA,
  diaDaSemana,
  horas,
  metros,
} from "../Ponto/formatos";
import { codigoDoErro, erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import {
  useDecidirAusencia,
  useDecidirPedido,
  useLancarFerias,
  useManterFalta,
  useMarcarRevista,
  type Pendencia,
} from "../../lib/rh";
import { DecidirModal } from "./DecidirModal";
import { JustificativasDaBatida, ROTULO_FORA_DO_HORARIO, textoDaRevista } from "./JustificativasDaBatida";
import { LancarMarcacaoModal } from "./LancarMarcacaoModal";

const ROTULO_DO_REVER: Record<string, string> = {
  evento_cancelado: "o evento foi cancelado ou excluído depois da batida",
  fora_da_escala: "a pessoa saiu da escala do evento depois da batida",
  dia_de_ferias: "batida em dia de férias",
  dia_de_ausencia: "batida em dia de ausência aceita",
  dia_sem_expediente: "batida em dia sem expediente",
};

const ACAO = "h-11";

function linkDoDia(pessoaId: number, dia: string): string {
  return `/rh/pessoas/${pessoaId}?aba=ponto&mes=${dia.slice(0, 7)}`;
}

/** Quem e quando, e o que é a pendência. O bloco inteiro leva ao mês da pessoa: um alvo de toque só. */
function Cabecalho({ pendencia, titulo }: { pendencia: Pendencia; titulo: string }) {
  return (
    <Link
      to={linkDoDia(pendencia.pessoa.id, pendencia.dia)}
      className="-mx-1 block min-h-11 min-w-0 rounded-md px-1 py-0.5 hover:bg-surface-2"
    >
      <p className="truncate text-xs font-medium text-muted">
        {pendencia.pessoa.nome} · {diaDaSemana(pendencia.dia)}
      </p>
      <p className="text-sm font-medium text-ink">{titulo}</p>
    </Link>
  );
}

function PedidoDeAjuste({ pendencia }: { pendencia: Extract<Pendencia, { tipo: "pedido_ajuste" }> }) {
  const decidir = useDecidirPedido();
  const [recusando, setRecusando] = useState(false);
  const { pedido, tentativas } = pendencia;
  return (
    <li className="space-y-2 px-3 py-3">
      <Cabecalho pendencia={pendencia} titulo={`Pede ajuste: ${ROTULO_DA_BATIDA[pedido.tipo]} às ${pedido.hora}`} />
      {pedido.evento?.titulo && <p className="text-xs text-muted">No evento {pedido.evento.titulo}</p>}
      <p className="break-words text-sm text-ink">"{pedido.motivo}"</p>
      {tentativas.length > 0 ? (
        <ul className="space-y-0.5 text-xs text-muted">
          {tentativas.map((t, indice) => (
            <li key={indice}>
              Tentativa recusada às {t.hora}: {ROTULO_DA_RECUSA[t.motivo_recusa] ?? t.motivo_recusa}
              {t.distancia_m !== null && `, a ${metros(t.distancia_m)}`}
              {t.precisao_m !== null && ` (precisão de ${metros(t.precisao_m)})`}
            </li>
          ))}
        </ul>
      ) : (
        <p className="text-xs text-muted">Nenhuma tentativa de batida registrada nesse dia.</p>
      )}
      <div className="flex flex-wrap gap-2">
        <Button size="sm" className={ACAO} loading={decidir.isPending && !recusando}
          onClick={() => decidir.mutate({ pedidoId: pedido.id, aceitar: true })}>
          Aceitar
        </Button>
        <Button size="sm" variant="outline" className={ACAO} onClick={() => setRecusando(true)}>
          Recusar
        </Button>
      </div>
      {decidir.isError && !recusando && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(decidir.error)}</p>
      )}
      <DecidirModal
        open={recusando}
        titulo="Recusar pedido de ajuste"
        rotulo="Motivo da recusa (a pessoa recebe este texto)"
        confirmar="Recusar pedido"
        pending={decidir.isPending}
        erroDoMotivo={erroDoCampo(decidir.error, "motivo")}
        erro={mensagemDoErro(decidir.error)}
        onClose={() => setRecusando(false)}
        onConfirmar={(motivo) =>
          decidir.mutate({ pedidoId: pedido.id, aceitar: false, motivo }, { onSuccess: () => setRecusando(false) })
        }
      />
    </li>
  );
}

function AusenciaADecidir({ pendencia }: { pendencia: Extract<Pendencia, { tipo: "ausencia" }> }) {
  const decidir = useDecidirAusencia();
  const [recusando, setRecusando] = useState(false);
  const { ausencia } = pendencia;
  return (
    <AusenciaItem
      ausencia={{ ...ausencia, pessoa: pendencia.pessoa }}
      comPessoa
      acoes={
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
          {/* Dentro do item (e não ao lado dele) para a lista seguir só com `<li>` como filho. */}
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
      }
    />
  );
}

function DiaSemBatida({ pendencia }: { pendencia: Extract<Pendencia, { tipo: "dia_sem_batida" }> }) {
  const manter = useManterFalta();
  const descontar = useLancarFerias();
  const [lancando, setLancando] = useState(false);
  const semRegra = codigoDoErro(descontar.error) === "sem_regra_de_ferias";
  const erro = mensagemDoErro(manter.error ?? descontar.error);
  return (
    <li className="space-y-2 px-3 py-3">
      <Cabecalho pendencia={pendencia} titulo={`Dia sem batida (${horas(pendencia.previsto_min)} previstas)`} />
      <div className="flex flex-wrap gap-2">
        <Button size="sm" variant="outline" className={ACAO} loading={manter.isPending}
          onClick={() => manter.mutate({ pessoaId: pendencia.pessoa.id, dia: pendencia.dia })}>
          Manter como falta
        </Button>
        <Button size="sm" variant="outline" className={ACAO} loading={descontar.isPending}
          onClick={() => descontar.mutate({ pessoaId: pendencia.pessoa.id, tipo: "falta", dia: pendencia.dia })}>
          Descontar das férias
        </Button>
        <Button size="sm" variant="ghost" className={ACAO} onClick={() => setLancando(true)}>
          Lançar batida
        </Button>
      </div>
      {erro && (
        <p className="text-sm text-red" role="alert">
          {erro}
          {semRegra && (
            <>
              {" "}
              <Link className="underline" to={`/rh/pessoas/${pendencia.pessoa.id}?aba=ferias`}>
                Definir a regra de férias
              </Link>
            </>
          )}
        </p>
      )}
      <LancarMarcacaoModal
        open={lancando}
        pessoaId={pendencia.pessoa.id}
        pessoaNome={pendencia.pessoa.nome}
        inicial={{ dia: pendencia.dia, tipo: "entrada" }}
        onClose={() => setLancando(false)}
      />
    </li>
  );
}

function DiaIncompleto({ pendencia }: { pendencia: Extract<Pendencia, { tipo: "dia_incompleto" }> }) {
  const [lancando, setLancando] = useState(false);
  return (
    <li className="space-y-2 px-3 py-3">
      <Cabecalho
        pendencia={pendencia}
        titulo={ROTULO_DA_PENDENCIA_DO_DIA[`falta_${pendencia.falta}`] ?? "Dia incompleto"}
      />
      <div className="flex flex-wrap gap-2">
        <Button size="sm" variant="outline" className={ACAO} onClick={() => setLancando(true)}>
          Lançar batida
        </Button>
      </div>
      <LancarMarcacaoModal
        open={lancando}
        pessoaId={pendencia.pessoa.id}
        pessoaNome={pendencia.pessoa.nome}
        inicial={{ dia: pendencia.dia, tipo: pendencia.falta }}
        onClose={() => setLancando(false)}
      />
    </li>
  );
}

function BatidaARever({ pendencia }: { pendencia: Extract<Pendencia, { tipo: "batida_a_rever" }> }) {
  const revista = useMarcarRevista();
  return (
    <li className="space-y-2 px-3 py-3">
      <Cabecalho
        pendencia={pendencia}
        titulo={
          pendencia.motivo === "fora_do_horario"
            ? ROTULO_FORA_DO_HORARIO
            : `Batida a rever: ${ROTULO_DO_REVER[pendencia.motivo] ?? pendencia.motivo}`
        }
      />
      {/* Acompanha qualquer motivo: férias ou evento cancelado vêm na frente, mas o motivo escrito
          pela pessoa também precisa ser lido (376, R-4). */}
      <JustificativasDaBatida justificativas={pendencia.justificativas} />
      <div className="flex flex-wrap gap-2">
        <Button size="sm" variant="outline" className={ACAO} loading={revista.isPending}
          onClick={() => revista.mutate(pendencia.marcacao_ids)}>
          {textoDaRevista(pendencia.motivo)}
        </Button>
      </div>
      {revista.isError && <p className="text-sm text-red" role="alert">{mensagemDoErro(revista.error)}</p>}
    </li>
  );
}

/** Um item da lista do que pede decisão do RH, com as ações daquele tipo de pendência. */
export function PendenciaItem({ pendencia }: { pendencia: Pendencia }) {
  switch (pendencia.tipo) {
    case "pedido_ajuste":
      return <PedidoDeAjuste pendencia={pendencia} />;
    case "ausencia":
      return <AusenciaADecidir pendencia={pendencia} />;
    case "dia_sem_batida":
      return <DiaSemBatida pendencia={pendencia} />;
    case "dia_incompleto":
      return <DiaIncompleto pendencia={pendencia} />;
    case "batida_a_rever":
      return <BatidaARever pendencia={pendencia} />;
    default:
      return null;
  }
}
