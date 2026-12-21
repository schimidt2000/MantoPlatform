import { useEffect, useMemo, useState, type FormEvent } from "react";
import { ApiRequestError, assetUrl } from "@manto/api-client";
import { MoneyInput } from "@manto/money";
import {
  Button,
  Combobox,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  Input,
  type ComboboxOption,
} from "@manto/ui";
import {
  ACEITA_FOTO,
  MAX_FOTOS,
  TAMANHO_MAXIMO,
  dataCurta,
  useAlterarCobranca,
  useCriarCobranca,
  useEventosDaPessoa,
  useInserirFoto,
  usePessoasDaCobranca,
  type CobrancaMaterial,
  type FormaCobranca,
  type PessoaDaCobranca,
  type TipoCobranca,
} from "../../lib/cobrancasMaterial";

const LABEL = "mb-1 block text-sm text-muted";
const CAMPO =
  "h-11 w-full rounded-md border border-line-strong bg-panel px-3 text-sm text-ink " +
  "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring aria-[invalid=true]:border-red";

interface Valores {
  material: string;
  tipo: TipoCobranca;
  eventId: string;
  valor: number;
  forma: FormaCobranca;
  cacheInteiro: boolean;
  valorPorCache: number;
  observacao: string;
}

/** O campo do formulário → a chave do erro que o servidor devolve em `fields`. */
const CHAVE_DO_ERRO: Partial<Record<keyof Valores, string>> = {
  eventId: "event_id",
  valorPorCache: "valor_por_cache",
  cacheInteiro: "valor_por_cache",
};

const EM_BRANCO: Valores = {
  material: "",
  tipo: "perdido",
  eventId: "",
  valor: 0,
  forma: "desconto_cache",
  cacheInteiro: false,
  valorPorCache: 0,
  observacao: "",
};

function ErroDoCampo({ texto }: { texto?: string }) {
  if (!texto) return null;
  return (
    <p className="mt-1 text-xs text-red" role="alert">
      {texto}
    </p>
  );
}

/** Dois ou três botões que funcionam como opção única (rádio), com alvo de toque de 44 px. */
function Opcoes<T extends string>({
  rotulo,
  valor,
  opcoes,
  onChange,
  disabled,
}: {
  rotulo: string;
  valor: T;
  opcoes: { valor: T; texto: string }[];
  onChange: (valor: T) => void;
  disabled?: boolean;
}) {
  return (
    <div role="radiogroup" aria-label={rotulo} className="flex flex-wrap gap-2">
      {opcoes.map((o) => {
        const marcado = o.valor === valor;
        return (
          <button
            key={o.valor}
            type="button"
            role="radio"
            aria-checked={marcado}
            disabled={disabled}
            onClick={() => onChange(o.valor)}
            className={`min-h-11 flex-1 rounded-md border px-3 text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring disabled:opacity-60 ${
              marcado
                ? "border-accent bg-accent-soft text-accent"
                : "border-line-strong bg-panel text-ink hover:bg-surface-2"
            }`}
          >
            {o.texto}
          </button>
        );
      })}
    </div>
  );
}

export interface CobrancaFormDialogProps {
  /** `null` = cobrança nova. */
  cobranca: CobrancaMaterial | null;
  open: boolean;
  /** Quem registra é Superadmin: a cobrança nasce aprovada. */
  superadmin: boolean;
  onClose: () => void;
  /** Depois de salvar: a cobrança gravada e quantas fotos não subiram (só no registro). */
  onSalva: (cobranca: CobrancaMaterial, fotosComFalha: number) => void;
}

/**
 * Registrar ou alterar a cobrança de material (feature 399).
 *
 * No registro pede a pessoa, o material, o valor e como será quitada; as fotos sobem depois de a
 * cobrança existir. Na alteração a pessoa não muda. Em cobrança já aprovada, o Financeiro altera só
 * a forma, o valor por cachê e a observação — o resto é do Superadmin (o servidor confere).
 */
export function CobrancaFormDialog({ cobranca, open, superadmin, onClose, onSalva }: CobrancaFormDialogProps) {
  const criar = useCriarCobranca();
  const alterar = useAlterarCobranca();
  const inserirFoto = useInserirFoto();

  const [valores, setValores] = useState<Valores>(EM_BRANCO);
  const [pessoa, setPessoa] = useState<PessoaDaCobranca | null>(null);
  const [busca, setBusca] = useState("");
  const [fotos, setFotos] = useState<File[]>([]);
  const [erros, setErros] = useState<Record<string, string>>({});
  const [erroGeral, setErroGeral] = useState<string | null>(null);
  const [enviandoFotos, setEnviandoFotos] = useState(false);

  const novo = cobranca === null;
  const aprovada = cobranca?.situacao === "em_aberto";
  /** Em cobrança aprovada, valor, material, tipo e evento são do Superadmin. */
  const travado = aprovada && !superadmin;

  useEffect(() => {
    if (!open) return;
    setErros({});
    setErroGeral(null);
    setFotos([]);
    setBusca("");
    criar.reset();
    alterar.reset();
    if (cobranca) {
      setPessoa(null);
      setValores({
        material: cobranca.material,
        tipo: cobranca.tipo,
        eventId: cobranca.event_id ? String(cobranca.event_id) : "",
        valor: cobranca.valor,
        forma: cobranca.forma,
        cacheInteiro: cobranca.forma === "desconto_cache" && cobranca.valor_por_cache === null,
        valorPorCache: cobranca.valor_por_cache ?? 0,
        observacao: cobranca.observacao,
      });
    } else {
      setPessoa(null);
      setValores(EM_BRANCO);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, cobranca?.id]);

  const pessoas = usePessoasDaCobranca(busca, open && novo);
  const talentoId = novo ? (pessoa?.id ?? null) : (cobranca?.talento_id ?? null);
  const eventos = useEventosDaPessoa(open ? talentoId : null);

  // A pessoa escolhida fica na lista mesmo quando a busca muda: sem isso o campo perde o nome.
  const opcoesDePessoa: ComboboxOption[] = useMemo(() => {
    const lista = pessoas.data?.items ?? [];
    const todas = pessoa && !lista.some((p) => p.id === pessoa.id) ? [pessoa, ...lista] : lista;
    return todas.map((p) => ({
      value: String(p.id),
      label: p.nome,
      imageUrl: assetUrl(p.foto, { largura: 128 }),
      imageShape: "circle",
    }));
  }, [pessoas.data, pessoa]);

  const salvando = criar.isPending || alterar.isPending || enviandoFotos;
  const limparErro = (campo: string) =>
    setErros((e) => {
      if (!(campo in e)) return e;
      const { [campo]: _fora, ...resto } = e;
      return resto;
    });
  /** Mexer no campo apaga o erro dele (a chave do erro é a do servidor). */
  const set = <K extends keyof Valores>(chave: K, valor: Valores[K]) => {
    setValores((v) => ({ ...v, [chave]: valor }));
    limparErro(CHAVE_DO_ERRO[chave] ?? chave);
  };

  const aoEscolherFotos = (lista: FileList | null) => {
    const escolhidas = Array.from(lista ?? []);
    const grandes = escolhidas.filter((f) => f.size > TAMANHO_MAXIMO).length;
    const cabem = escolhidas.filter((f) => f.size <= TAMANHO_MAXIMO).slice(0, MAX_FOTOS);
    setFotos(cabem);
    setErros((e) => {
      const { fotos: _fora, ...resto } = e;
      if (grandes) return { ...resto, fotos: "Cada foto pode ter até 10 MB." };
      if (escolhidas.length > MAX_FOTOS) return { ...resto, fotos: `A cobrança aceita até ${MAX_FOTOS} fotos.` };
      return resto;
    });
  };

  const validar = (): Record<string, string> => {
    const e: Record<string, string> = {};
    if (novo && !pessoa) e.talento_id = "Selecione a pessoa.";
    if (!valores.material.trim()) e.material = "Informe o que foi perdido ou danificado.";
    if (valores.valor <= 0) e.valor = "Informe um valor maior que zero.";
    if (valores.forma === "desconto_cache" && !valores.cacheInteiro && valores.valorPorCache <= 0) {
      e.valor_por_cache = "Informe o valor por cachê, ou selecione o cachê inteiro.";
    }
    return e;
  };

  const aoFalhar = (erro: Error) => {
    if (erro instanceof ApiRequestError && erro.fields && Object.keys(erro.fields).length) setErros(erro.fields);
    else setErroGeral(erro.message || "Não foi possível salvar a cobrança. Tente novamente.");
  };

  const enviarFotos = async (id: number): Promise<number> => {
    let falhas = 0;
    setEnviandoFotos(true);
    for (const foto of fotos) {
      try {
        await inserirFoto.mutateAsync({ id, foto });
      } catch {
        falhas += 1;
      }
    }
    setEnviandoFotos(false);
    return falhas;
  };

  const salvar = (evento: FormEvent) => {
    evento.preventDefault();
    setErroGeral(null);
    const locais = validar();
    setErros(locais);
    if (Object.keys(locais).length) return;

    const combinado = {
      forma: valores.forma,
      valor_por_cache:
        valores.forma === "desconto_cache" && !valores.cacheInteiro ? valores.valorPorCache : null,
      observacao: valores.observacao.trim(),
    };
    const dados = {
      material: valores.material.trim(),
      tipo: valores.tipo,
      event_id: valores.eventId ? Number(valores.eventId) : null,
      valor: valores.valor,
    };
    if (cobranca) {
      alterar.mutate(
        { id: cobranca.id, ...(travado ? {} : dados), ...combinado },
        { onSuccess: (salva) => onSalva(salva, 0), onError: aoFalhar },
      );
      return;
    }
    if (!pessoa) return;
    criar.mutate(
      { talento_id: pessoa.id, ...dados, ...combinado },
      {
        onSuccess: async (salva) => onSalva(salva, fotos.length ? await enviarFotos(salva.id) : 0),
        onError: aoFalhar,
      },
    );
  };

  return (
    <Dialog open={open} onOpenChange={(proximo) => !proximo && !salvando && onClose()}>
      <DialogContent open={open} className="max-w-lg">
        <DialogHeader>
          <DialogTitle>{novo ? "Nova cobrança de material" : "Alterar cobrança"}</DialogTitle>
          <DialogDescription>
            {novo
              ? superadmin
                ? "A cobrança já nasce aprovada. A pessoa é avisada pelo e-mail da ficha e vê a cobrança no Portal do Artista."
                : "A cobrança aguarda a aprovação de um Superadmin. Até lá, nenhum cachê é descontado."
              : cobranca?.talento_nome}
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={salvar} className="space-y-4" noValidate>
          {novo && (
            <div>
              <label className={LABEL} htmlFor="cobranca-pessoa">
                Pessoa
              </label>
              <Combobox
                id="cobranca-pessoa"
                options={opcoesDePessoa}
                value={pessoa ? String(pessoa.id) : null}
                loading={pessoas.isFetching}
                invalid={Boolean(erros.talento_id)}
                clearable
                placeholder="Buscar pelo nome…"
                hintMessage="Digite ao menos 2 letras do nome."
                emptyMessage="Nenhuma pessoa encontrada."
                onQueryChange={setBusca}
                onChange={(valor) => {
                  const escolhida = (pessoas.data?.items ?? []).find((p) => String(p.id) === valor) ?? null;
                  setPessoa(valor ? (escolhida ?? pessoa) : null);
                  set("eventId", "");
                  limparErro("talento_id");
                }}
              />
              <ErroDoCampo texto={erros.talento_id} />
            </div>
          )}

          <div>
            <label className={LABEL} htmlFor="cobranca-material">
              O que foi perdido ou danificado
            </label>
            <Input
              id="cobranca-material"
              value={valores.material}
              maxLength={160}
              placeholder="Ex.: capa do figurino da Rainha"
              aria-invalid={Boolean(erros.material)}
              disabled={travado || salvando}
              onChange={(e) => set("material", e.target.value)}
            />
            <ErroDoCampo texto={erros.material} />
          </div>

          <div>
            <span className={LABEL}>O que houve</span>
            <Opcoes
              rotulo="O que houve"
              valor={valores.tipo}
              disabled={travado || salvando}
              opcoes={[
                { valor: "perdido", texto: "Perdido" },
                { valor: "danificado", texto: "Danificado" },
              ]}
              onChange={(v) => set("tipo", v)}
            />
            <ErroDoCampo texto={erros.tipo} />
          </div>

          <div>
            <label className={LABEL} htmlFor="cobranca-evento">
              Evento (opcional)
            </label>
            <select
              id="cobranca-evento"
              className={CAMPO}
              value={valores.eventId}
              aria-invalid={Boolean(erros.event_id)}
              disabled={travado || salvando || talentoId === null}
              onChange={(e) => set("eventId", e.target.value)}
            >
              <option value="">
                {talentoId === null ? "Selecione a pessoa primeiro" : "Sem evento"}
              </option>
              {/* O evento já ligado pode ter saído da janela dos recentes: continua na lista. */}
              {cobranca?.event_id &&
                !(eventos.data?.items ?? []).some((ev) => ev.event_id === cobranca.event_id) && (
                  <option value={String(cobranca.event_id)}>
                    {[dataCurta(cobranca.evento_data), cobranca.evento_titulo].filter(Boolean).join(" · ")}
                  </option>
                )}
              {(eventos.data?.items ?? []).map((ev) => (
                <option key={ev.event_id} value={String(ev.event_id)}>
                  {[dataCurta(ev.data), ev.titulo, ev.personagem].filter(Boolean).join(" · ")}
                </option>
              ))}
            </select>
            <ErroDoCampo texto={erros.event_id} />
          </div>

          <div>
            <label className={LABEL} htmlFor="cobranca-valor">
              Valor da cobrança
            </label>
            <MoneyInput
              id="cobranca-valor"
              className={CAMPO}
              value={valores.valor}
              aria-invalid={Boolean(erros.valor)}
              disabled={travado || salvando}
              onValueChange={(v) => set("valor", v)}
            />
            <ErroDoCampo texto={erros.valor} />
            {travado && (
              <p className="mt-1 text-xs text-muted">
                Depois da aprovação, só o Superadmin altera o valor, o material e o evento.
              </p>
            )}
          </div>

          <div>
            <span className={LABEL}>Como será quitada</span>
            <Opcoes
              rotulo="Como será quitada"
              valor={valores.forma}
              disabled={salvando}
              opcoes={[
                { valor: "desconto_cache", texto: "Desconto nos cachês" },
                { valor: "pagamento_direto", texto: "Pagamento direto" },
              ]}
              onChange={(v) => set("forma", v)}
            />
            <ErroDoCampo texto={erros.forma} />
            <p className="mt-1 text-xs text-muted">
              {valores.forma === "desconto_cache"
                ? "A Planilha de Pagamentos desconta dos próximos cachês da pessoa até quitar. Um pagamento direto também pode ser registrado."
                : "A pessoa paga à Manto e o Financeiro registra com o comprovante. Nenhum cachê é descontado."}
            </p>
          </div>

          {valores.forma === "desconto_cache" && (
            <div>
              <label className={LABEL} htmlFor="cobranca-por-cache">
                Quanto descontar de cada cachê
              </label>
              <MoneyInput
                id="cobranca-por-cache"
                className={CAMPO}
                value={valores.cacheInteiro ? 0 : valores.valorPorCache}
                aria-invalid={Boolean(erros.valor_por_cache)}
                disabled={valores.cacheInteiro || salvando}
                onValueChange={(v) => set("valorPorCache", v)}
              />
              <label className="mt-2 flex min-h-11 items-center gap-2 text-sm text-ink">
                <input
                  type="checkbox"
                  className="h-4 w-4"
                  checked={valores.cacheInteiro}
                  disabled={salvando}
                  onChange={(e) => set("cacheInteiro", e.target.checked)}
                />
                Descontar o cachê inteiro
              </label>
              <ErroDoCampo texto={erros.valor_por_cache} />
            </div>
          )}

          <div>
            <label className={LABEL} htmlFor="cobranca-observacao">
              Observação (opcional)
            </label>
            <textarea
              id="cobranca-observacao"
              rows={3}
              className={`${CAMPO} h-auto py-2`}
              value={valores.observacao}
              disabled={salvando}
              onChange={(e) => set("observacao", e.target.value)}
            />
          </div>

          {novo && (
            <div>
              <label className={LABEL} htmlFor="cobranca-fotos">
                Fotos do material (opcional, até {MAX_FOTOS})
              </label>
              <input
                id="cobranca-fotos"
                type="file"
                multiple
                accept={ACEITA_FOTO}
                disabled={salvando}
                className="block w-full text-sm text-ink file:mr-3 file:h-11 file:rounded-md file:border file:border-line-strong file:bg-panel file:px-4 file:text-sm file:font-medium file:text-ink"
                onChange={(e) => aoEscolherFotos(e.target.files)}
              />
              {fotos.length > 0 && (
                <p className="mt-1 text-xs text-muted">
                  {fotos.length === 1 ? "1 foto selecionada." : `${fotos.length} fotos selecionadas.`}
                </p>
              )}
              <ErroDoCampo texto={erros.fotos} />
            </div>
          )}

          {erroGeral && (
            <p className="text-sm text-red" role="alert">
              {erroGeral}
            </p>
          )}

          <div className="flex flex-wrap justify-end gap-2">
            <Button type="button" variant="ghost" onClick={onClose} disabled={salvando}>
              Cancelar
            </Button>
            <Button type="submit" loading={salvando}>
              {novo ? "Registrar cobrança" : "Salvar"}
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  );
}
