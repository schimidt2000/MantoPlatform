import { useRef, useState } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { Badge, Button, PageHeader, Skeleton } from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import { AusenciaItem } from "../components/Ponto/AusenciaItem";
import { AvisarAusenciaModal } from "../components/Ponto/AvisarAusenciaModal";
import { BaterPontoCard } from "../components/Ponto/BaterPontoCard";
import { EspelhoDoMes } from "../components/Ponto/EspelhoDoMes";
import { FeriasCard } from "../components/Ponto/FeriasCard";
import { LembretesDoPonto } from "../components/Ponto/LembretesDoPonto";
import { PedirAjusteModal, type PedidoInicial } from "../components/Ponto/PedirAjusteModal";
import { ResumoDaSemana } from "../components/Ponto/ResumoDaSemana";
import { COR_DA_DECISAO, ROTULO_DA_BATIDA, ROTULO_DO_PEDIDO, diaMes } from "../components/Ponto/formatos";
import {
  mensagemDoErro,
  useAnexarNaAusencia,
  useCancelarAusencia,
  useCancelarPedido,
  useMeuPonto,
  useMinhasAusencias,
  type Ausencia,
  type PedidoDeAjuste,
} from "../lib/ponto";

function Pedido({ pedido }: { pedido: PedidoDeAjuste }) {
  const cancelar = useCancelarPedido();
  return (
    <li className="space-y-2 px-3 py-3">
      <div className="flex items-start justify-between gap-2">
        <div className="min-w-0">
          <p className="text-sm font-medium text-ink">
            {ROTULO_DA_BATIDA[pedido.tipo]} às {pedido.hora} · {diaMes(pedido.dia)}
          </p>
          {pedido.evento?.titulo && (
            <p className="truncate text-xs text-muted">No evento {pedido.evento.titulo}</p>
          )}
          <p className="break-words text-sm text-muted">{pedido.motivo}</p>
        </div>
        <Badge tone={COR_DA_DECISAO[pedido.situacao]}>{ROTULO_DO_PEDIDO[pedido.situacao]}</Badge>
      </div>
      {pedido.motivo_recusa && <p className="text-sm text-red">Motivo da recusa: {pedido.motivo_recusa}</p>}
      {pedido.situacao === "a_decidir" && (
        <Button variant="outline" size="sm" className="h-11" loading={cancelar.isPending}
          onClick={() => cancelar.mutate(pedido.id)}>
          Cancelar pedido
        </Button>
      )}
      {cancelar.isError && <p className="text-sm text-red" role="alert">{mensagemDoErro(cancelar.error)}</p>}
    </li>
  );
}

function MinhaAusencia({ ausencia }: { ausencia: Ausencia }) {
  const cancelar = useCancelarAusencia();
  const anexar = useAnexarNaAusencia();
  const arquivo = useRef<HTMLInputElement>(null);
  const erro = mensagemDoErro(cancelar.error ?? anexar.error);
  return (
    <AusenciaItem
      ausencia={ausencia}
      acoes={
        ausencia.situacao === "a_decidir" ? (
          <>
            <input
              ref={arquivo}
              type="file"
              accept="image/*,application/pdf"
              className="sr-only"
              aria-label="Arquivo do atestado"
              onChange={(e) => {
                const escolhido = e.target.files?.[0];
                if (escolhido) anexar.mutate({ ausenciaId: ausencia.id, arquivo: escolhido });
                e.target.value = "";
              }}
            />
            <Button variant="outline" size="sm" className="h-11" loading={anexar.isPending}
              onClick={() => arquivo.current?.click()}>
              Inserir atestado
            </Button>
            <Button variant="ghost" size="sm" className="h-11" loading={cancelar.isPending}
              onClick={() => cancelar.mutate(ausencia.id)}>
              Cancelar aviso
            </Button>
            {erro && <p className="w-full text-sm text-red" role="alert">{erro}</p>}
          </>
        ) : undefined
      }
    />
  );
}

/**
 * "Meu ponto": bater, ver a semana e o mês, pedir ajuste, avisar ausência e acompanhar as férias.
 * Desenhada para o celular (390 px): uma coluna, botões de 56 px e nenhuma tabela.
 */
export function MeuPontoPage() {
  const reduceMotion = useReducedMotion();
  const [mes, setMes] = useState<string | undefined>(undefined);
  const ponto = useMeuPonto(mes);
  const ausencias = useMinhasAusencias(ponto.isSuccess);
  const [pedido, setPedido] = useState<PedidoInicial | null>(null);
  const [avisando, setAvisando] = useState(false);

  const semJornada = ponto.error instanceof ApiRequestError && ponto.error.status === 403;
  const dados = ponto.data;
  const lista = ausencias.data?.ausencias ?? [];

  return (
    <div className="mx-auto w-full max-w-xl space-y-4 p-4 sm:p-6">
      <PageHeader title="Meu ponto" className="mb-0" />

      {ponto.isLoading && <Skeleton className="h-48 w-full" />}

      {ponto.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          {semJornada
            ? "O RH ainda não cadastrou a sua jornada. Fale com o RH para começar a bater o ponto."
            : "Não foi possível carregar o seu ponto. Tente novamente."}
        </div>
      )}

      {dados && (
        <motion.div
          initial={reduceMotion ? false : { opacity: 0, y: 8 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.22, ease: "easeOut" }}
          className="space-y-4"
        >
          <BaterPontoCard ponto={dados} estadoDosLembretesNaTela />

          <div className="grid grid-cols-2 gap-2">
            <Button variant="outline" className="h-12" onClick={() => setPedido({})}>
              Pedir ajuste
            </Button>
            <Button variant="outline" className="h-12" onClick={() => setAvisando(true)}>
              Avisar ausência
            </Button>
          </div>

          {/* O estado dos lembretes neste aparelho (376), discreto e só nesta tela: a oferta mora
              no cartão, que também aparece no Início. */}
          <LembretesDoPonto ponto={dados} modo="estado" />

          <ResumoDaSemana semana={dados.semana} />

          {dados.pedidos.length > 0 && (
            <section className="rounded-xl border border-line bg-panel" aria-label="Pedidos de ajuste">
              <h2 className="border-b border-line p-3 text-sm font-semibold text-ink">Pedidos de ajuste</h2>
              <ul className="divide-y divide-line">
                {dados.pedidos.map((p) => <Pedido key={p.id} pedido={p} />)}
              </ul>
            </section>
          )}

          {lista.length > 0 && (
            <section className="rounded-xl border border-line bg-panel" aria-label="Ausências">
              <h2 className="border-b border-line p-3 text-sm font-semibold text-ink">Ausências</h2>
              <ul className="divide-y divide-line">
                {lista.map((a) => <MinhaAusencia key={a.id} ausencia={a} />)}
              </ul>
            </section>
          )}

          <EspelhoDoMes mes={dados.mes.ref} dias={dados.mes.dias} onMudarMes={setMes} />

          {dados.ferias && <FeriasCard ferias={dados.ferias} />}
        </motion.div>
      )}

      <PedirAjusteModal open={pedido !== null} onClose={() => setPedido(null)} inicial={pedido ?? undefined} />
      <AvisarAusenciaModal open={avisando} onClose={() => setAvisando(false)} />
    </div>
  );
}
