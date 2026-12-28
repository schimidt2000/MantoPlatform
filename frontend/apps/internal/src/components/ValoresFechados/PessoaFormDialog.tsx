import { useEffect, useMemo, useRef, useState, type FormEvent } from "react";
import { ApiRequestError } from "@manto/api-client";
import { MoneyInput, formatBRL } from "@manto/money";
import {
  Button,
  Combobox,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@manto/ui";
import { usePessoasDaCobranca } from "../../lib/cobrancasMaterial";
import {
  contar,
  quando,
  useSalvarPessoa,
  type EventoDoPacote,
  type PacoteDetalhe,
  type PessoaDoPacote,
  type PessoaInput,
  type VagaDoEvento,
  type VagaPedida,
} from "../../lib/valoresFechados";
import { CAMPO, ErroDoCampo, LABEL } from "./campos";

interface PessoaFormDialogProps {
  open: boolean;
  pacote: PacoteDetalhe;
  /** `null` = pessoa nova. */
  pessoa: PessoaDoPacote | null;
  onClose: () => void;
  onSalva: (nome: string) => void;
}

/** Por que esta vaga não pode ser marcada; `null` quando pode. */
function impedimento(vaga: VagaDoEvento, talentId: number | null, pessoaId: number | null): string | null {
  if (pessoaId !== null && vaga.pessoa_id === pessoaId) return null;
  if (vaga.talent_id !== null && vaga.talent_id !== talentId) return vaga.talento ?? "outra pessoa";
  if (vaga.outro_pacote) return `já está em ${vaga.outro_pacote}`;
  if (vaga.situacao !== "nao_pago") return "o cachê já foi para o banco";
  return null;
}

/**
 * Valor fechado de uma pessoa (feature 401): quanto, por quais vagas e a observação.
 *
 * Vaga vazia marcada escala a pessoa (e manda o convite, se o evento ainda não aconteceu); a função de
 * apoio cria a vaga no evento. A divisão entre as vagas é do servidor e só aparece para conferir; quem
 * quiser corrigi-la abre "Alterar a divisão". Depois que o pagamento foi para o banco, só o valor e a
 * observação mudam.
 */
export function PessoaFormDialog({ open, pacote, pessoa, onClose, onSalva }: PessoaFormDialogProps) {
  const salvar = useSalvarPessoa(pacote.id);
  const [escolhida, setEscolhida] = useState<{ id: number; nome: string } | null>(null);
  const [busca, setBusca] = useState("");
  const [valor, setValor] = useState(0);
  const [observacao, setObservacao] = useState("");
  const [marcadas, setMarcadas] = useState<ReadonlySet<number>>(new Set());
  /** Função de apoio a criar, por evento. */
  const [apoio, setApoio] = useState<Record<number, string>>({});
  const [divisao, setDivisao] = useState<Record<number, number> | null>(null);
  const [erros, setErros] = useState<Record<string, string>>({});
  const [erroGeral, setErroGeral] = useState<string | null>(null);
  const formulario = useRef<HTMLFormElement>(null);

  // A lista de vagas é longa e o Salvar fica à vista: sem isto, o erro de um campo do alto não aparece.
  useEffect(() => {
    if (Object.keys(erros).length || erroGeral)
      formulario.current?.querySelector('[role="alert"]')?.scrollIntoView({ block: "center" });
  }, [erros, erroGeral]);

  const pessoas = usePessoasDaCobranca(busca, open && !pessoa);
  const talentId = pessoa?.talent_id ?? escolhida?.id ?? null;
  const noBanco = pessoa !== null && pessoa.situacao !== "nao_pago";
  const vivas = useMemo(() => (pessoa?.vagas ?? []).filter((v) => !v.cancelado), [pessoa]);

  useEffect(() => {
    if (!open) return;
    setEscolhida(null);
    setBusca("");
    setValor(pessoa?.valor ?? 0);
    setObservacao(pessoa?.observacao ?? "");
    setMarcadas(new Set((pessoa?.vagas ?? []).filter((v) => !v.cancelado).map((v) => v.role_id)));
    setApoio({});
    setDivisao(null);
    setErros({});
    setErroGeral(null);
    // Só ao abrir: um refetch com o diálogo aberto não pode apagar o que foi digitado.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const limparErro = (chave: string) => setErros(({ [chave]: _fora, ...resto }) => resto);

  const escolher = (id: string | null) => {
    const achada = (pessoas.data?.items ?? []).find((p) => String(p.id) === id);
    const nova = id && achada ? { id: achada.id, nome: achada.nome } : null;
    setEscolhida(nova);
    limparErro("talent_id");
    // As vagas em que a pessoa já está escalada entram marcadas, menos as que já têm cachê: num período
    // cabe outro trabalho dela com valor próprio, e marcar sozinho trocaria esse cachê.
    setMarcadas(
      new Set(
        nova
          ? pacote.eventos
              .flatMap((e) => e.vagas)
              .filter((v) => v.talent_id === nova.id && !v.cache && impedimento(v, nova.id, null) === null)
              .map((v) => v.role_id)
          : [],
      ),
    );
  };

  const alternar = (roleId: number) => {
    limparErro("vagas");
    setDivisao(null);
    setMarcadas((atual) => {
      const proximo = new Set(atual);
      if (!proximo.delete(roleId)) proximo.add(roleId);
      return proximo;
    });
  };

  const quantas = marcadas.size + Object.keys(apoio).length;
  const mudouVagas =
    Object.keys(apoio).length > 0 ||
    marcadas.size !== vivas.length ||
    vivas.some((v) => !marcadas.has(v.role_id));
  const comCache = pacote.eventos
    .flatMap((e) => e.vagas)
    .filter((v) => marcadas.has(v.role_id) && v.pessoa_id === null && (v.cache ?? 0) > 0);
  const somaDaDivisao = divisao
    ? vivas.reduce((soma, v) => soma + Math.round((divisao[v.role_id] ?? 0) * 100), 0) / 100
    : 0;

  const enviar = (e: FormEvent) => {
    e.preventDefault();
    setErroGeral(null);
    const locais: Record<string, string> = {};
    if (talentId === null) locais.talent_id = "Selecione a pessoa.";
    if (valor <= 0) locais.valor = "Informe o valor fechado.";
    if (!noBanco && quantas === 0) locais.vagas = "Marque pelo menos uma vaga.";
    if (Object.values(apoio).some((f) => !f.trim())) locais.vagas = "Informe a função da pessoa no evento.";
    if (divisao && somaDaDivisao !== valor)
      locais.divisao = `A soma das partes é R$ ${formatBRL(somaDaDivisao)} e o valor fechado é R$ ${formatBRL(valor)}.`;
    setErros(locais);
    if (Object.keys(locais).length) return;

    const vagas: VagaPedida[] = [
      ...Array.from(marcadas, (role_id) => ({ role_id })),
      ...Object.entries(apoio).map(([id, funcao]) => ({ event_id: Number(id), funcao: funcao.trim() })),
    ];
    const corpo: PessoaInput = {
      valor,
      observacao: observacao.trim(),
      ...(!pessoa || mudouVagas ? { vagas } : {}),
      ...(divisao ? { divisao } : {}),
    };
    salvar.mutate(pessoa ? { id: pessoa.id, ...corpo } : { talent_id: talentId!, ...corpo }, {
      onSuccess: () => onSalva(pessoa?.nome ?? escolhida?.nome ?? ""),
      onError: (erro) => {
        if (erro instanceof ApiRequestError && erro.fields && Object.keys(erro.fields).length)
          setErros(erro.fields);
        else setErroGeral(erro.message || "Não foi possível salvar. Tente novamente.");
      },
    });
  };

  return (
    <Dialog open={open} onOpenChange={(proximo) => !proximo && !salvar.isPending && onClose()}>
      <DialogContent open={open} className="max-w-xl">
        <DialogHeader>
          <DialogTitle>{pessoa ? pessoa.nome : "Inserir pessoa"}</DialogTitle>
          <DialogDescription>
            {noBanco
              ? "O pagamento já foi para o banco: só o valor e a observação mudam. A diferença vira um item novo na Planilha."
              : "Um valor só, pelas vagas marcadas. A pessoa vê este valor no Portal, nunca a divisão."}
          </DialogDescription>
        </DialogHeader>

        <form ref={formulario} onSubmit={enviar} className="space-y-4" noValidate>
          {!pessoa && (
            <div>
              <label className={LABEL} htmlFor="valor-pessoa">
                Pessoa
              </label>
              <Combobox
                id="valor-pessoa"
                options={(pessoas.data?.items ?? []).map((p) => ({ value: String(p.id), label: p.nome }))}
                value={escolhida ? String(escolhida.id) : null}
                loading={pessoas.isFetching}
                invalid={Boolean(erros.talent_id)}
                clearable
                placeholder="Buscar pelo nome…"
                hintMessage="Digite ao menos 2 letras do nome."
                emptyMessage="Nenhuma pessoa encontrada."
                onQueryChange={setBusca}
                onChange={escolher}
              />
              <ErroDoCampo texto={erros.talent_id} />
            </div>
          )}

          <div>
            <label className={LABEL} htmlFor="valor-fechado">
              Valor fechado
            </label>
            <MoneyInput
              id="valor-fechado"
              className={CAMPO}
              value={valor}
              aria-invalid={Boolean(erros.valor)}
              onValueChange={(v) => {
                setValor(v);
                limparErro("valor");
              }}
            />
            <ErroDoCampo texto={erros.valor} />
          </div>

          <div>
            <label className={LABEL} htmlFor="valor-observacao">
              Observação (opcional)
            </label>
            <input
              id="valor-observacao"
              className={CAMPO}
              value={observacao}
              maxLength={300}
              placeholder="Inclui 300 da divulgação na TV"
              aria-describedby="valor-observacao-nota"
              onChange={(e) => setObservacao(e.target.value)}
            />
            <p id="valor-observacao-nota" className="mt-1 text-xs text-muted">
              Aparece na Planilha e no Portal da pessoa.
            </p>
            <ErroDoCampo texto={erros.observacao} />
          </div>

          {!noBanco && (
            <fieldset className="min-w-0">
              <legend className={LABEL}>
                Vagas <span className="text-ink">({contar(quantas, "marcada", "marcadas")})</span>
              </legend>
              <ErroDoCampo texto={erros.vagas} />
              {comCache.length > 0 && (
                <p className="mb-2 rounded-md bg-gold-soft px-3 py-2 text-xs text-gold-ink" role="note">
                  {contar(comCache.length, "vaga já tem", "vagas já têm")} cachê (R${" "}
                  {formatBRL(comCache.reduce((s, v) => s + (v.cache ?? 0), 0))} no total). Ele será substituído
                  pelo valor fechado.
                </p>
              )}
              {pacote.eventos.length === 0 && (
                <p className="text-sm text-muted">Nenhum evento no período do pacote.</p>
              )}
              <ul className="space-y-2">
                {pacote.eventos.map((evento) => (
                  <EventoComVagas
                    key={evento.id}
                    evento={evento}
                    talentId={talentId}
                    pessoaId={pessoa?.id ?? null}
                    marcadas={marcadas}
                    onAlternar={alternar}
                    funcao={apoio[evento.id]}
                    onFuncao={(funcao) => {
                      limparErro("vagas");
                      setDivisao(null);
                      setApoio(({ [evento.id]: _fora, ...resto }) =>
                        funcao === null ? resto : { ...resto, [evento.id]: funcao },
                      );
                    }}
                  />
                ))}
              </ul>
            </fieldset>
          )}

          {pessoa && !noBanco && !mudouVagas && vivas.length > 1 && (
            <div>
              {divisao ? (
                <>
                  <p className={LABEL}>Divisão entre as vagas</p>
                  <ul className="space-y-2">
                    {vivas.map((v) => (
                      <li key={v.role_id} className="flex items-center justify-between gap-3">
                        <span className="min-w-0 break-words text-sm text-ink">
                          {v.titulo}
                          <span className="block text-xs text-muted">
                            {quando(v.inicio)} · {v.funcao}
                            {v.limite !== null ? ` · limite R$ ${formatBRL(v.limite)}` : ""}
                          </span>
                        </span>
                        <MoneyInput
                          className={`${CAMPO} !w-28 shrink-0`}
                          value={divisao[v.role_id] ?? 0}
                          aria-label={`Parte de ${v.titulo}`}
                          onValueChange={(parte) => {
                            limparErro("divisao");
                            setDivisao((atual) => ({ ...atual, [v.role_id]: parte }));
                          }}
                        />
                      </li>
                    ))}
                  </ul>
                  <p className={`mt-2 text-xs ${somaDaDivisao === valor ? "text-muted" : "text-red"}`}>
                    Soma: R$ {formatBRL(somaDaDivisao)}. Tem de dar R$ {formatBRL(valor)}.
                  </p>
                  <ErroDoCampo texto={somaDaDivisao === valor ? erros.divisao : undefined} />
                </>
              ) : (
                <button
                  type="button"
                  className="min-h-11 text-sm font-medium text-blue hover:underline"
                  onClick={() => setDivisao(Object.fromEntries(vivas.map((v) => [v.role_id, v.parte])))}
                >
                  Alterar a divisão entre as vagas
                </button>
              )}
            </div>
          )}

          {erroGeral && (
            <p className="rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
              {erroGeral}
            </p>
          )}
          <DialogFooter className="sticky -bottom-5 -mx-5 -mb-5 border-t border-line bg-panel px-5 py-3">
            <Button type="button" variant="outline" disabled={salvar.isPending} onClick={onClose}>
              Cancelar
            </Button>
            <Button type="submit" loading={salvar.isPending}>
              Salvar
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
}

function EventoComVagas({
  evento,
  talentId,
  pessoaId,
  marcadas,
  onAlternar,
  funcao,
  onFuncao,
}: {
  evento: EventoDoPacote;
  talentId: number | null;
  pessoaId: number | null;
  marcadas: ReadonlySet<number>;
  onAlternar: (roleId: number) => void;
  funcao: string | undefined;
  onFuncao: (funcao: string | null) => void;
}) {
  const livres = evento.vagas.filter((v) => impedimento(v, talentId, pessoaId) === null);
  const ocupadas = evento.vagas.filter((v) => impedimento(v, talentId, pessoaId) !== null);
  const marcado = funcao !== undefined || livres.some((v) => marcadas.has(v.role_id));
  return (
    <li className={`rounded-md border p-2.5 ${marcado ? "border-accent" : "border-line"}`}>
      <p className="break-words text-sm font-medium text-ink">{evento.titulo}</p>
      {/* O endereço distingue as visitas da mesma noite: o título e a hora se repetem. */}
      <p className="break-words text-xs text-muted">
        {quando(evento.inicio)}
        {evento.local ? ` · ${evento.local}` : ""}
      </p>
      {livres.map((v) => (
        <label key={v.role_id} className="flex min-h-11 cursor-pointer items-center gap-2.5 text-sm text-ink">
          <input
            type="checkbox"
            className="h-5 w-5 shrink-0"
            checked={marcadas.has(v.role_id)}
            onChange={() => onAlternar(v.role_id)}
          />
          <span className="min-w-0 break-words">
            {v.funcao}
            {v.talent_id === null && <span className="text-xs text-muted"> · sem pessoa</span>}
            {v.pessoa_id === null && (v.cache ?? 0) > 0 && (
              <span className="text-xs text-gold-ink"> · cachê de R$ {formatBRL(v.cache ?? 0)}</span>
            )}
          </span>
        </label>
      ))}
      {funcao !== undefined ? (
        <div className="mt-1 flex items-center gap-2">
          <input
            className={CAMPO}
            value={funcao}
            maxLength={120}
            placeholder="Função: Maquiador, Motorista…"
            aria-label={`Função da pessoa em ${evento.titulo}`}
            onChange={(e) => onFuncao(e.target.value)}
          />
          <Button type="button" variant="ghost" onClick={() => onFuncao(null)}>
            Tirar
          </Button>
        </div>
      ) : (
        <button
          type="button"
          className="min-h-11 text-sm text-blue hover:underline"
          onClick={() => onFuncao("")}
        >
          Outra função neste evento
        </button>
      )}
      {ocupadas.length > 0 && (
        <p className="break-words text-xs text-muted">
          {ocupadas.map((v) => `${v.funcao}: ${impedimento(v, talentId, pessoaId)}`).join(" · ")}
        </p>
      )}
    </li>
  );
}
