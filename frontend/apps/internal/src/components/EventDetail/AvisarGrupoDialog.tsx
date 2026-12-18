import { useEffect, useMemo, useRef, useState } from "react";
import {
  Button,
  Combobox,
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Input,
  cn,
  type ComboboxOption,
} from "@manto/ui";
import { assetUrl } from "@manto/api-client";
import {
  useGravarAvisoGrupo,
  useOpcoesAvisoGrupo,
  type BlocoDoAviso,
  type ConteudoDoAviso,
  type FonteDaFoto,
  type OpcoesDoAviso,
  type PersonagemDasOpcoes,
  type PersonagemDoAviso,
} from "../../lib/avisoGrupo";
import {
  canvasParaPng,
  carregarFotos,
  compartilharImagem,
  copiarImagem,
  nomeComQuantidade,
  podeCompartilharArquivo,
  renderizarAviso,
  type FotosCarregadas,
} from "../../lib/avisoGrupoImagem";
import { useFigurinoSheets } from "../../lib/figurino";
import { FotoAmpliada } from "./FotoAmpliada";

/**
 * "Avisar grupo" (feature 392): monta a imagem que a Comercial cola nos grupos do WhatsApp
 * (Casting, Figurino, Manto Produções) no lugar da captura da tela do evento, que levava valor e
 * dado da cliente. Personagens, data, local e "Sobre o evento" vêm ligados; o figurino é adicional,
 * com a foto da ficha ou do catálogo escolhida por personagem e vista em tamanho grande.
 */

const TITULOS_RAPIDOS = ["Entrou evento", "Mudança no evento", "Lembrete"];

const BLOCOS: { chave: BlocoDoAviso; rotulo: string }[] = [
  { chave: "personagens", rotulo: "Personagens" },
  { chave: "data", rotulo: "Data e horário" },
  { chave: "local", rotulo: "Local" },
  { chave: "sobre", rotulo: "Sobre o evento" },
  { chave: "observacao", rotulo: "Observação geral" },
  { chave: "figurino", rotulo: "Figurino (com foto)" },
];

const BLOCOS_PADRAO: Record<BlocoDoAviso, boolean> = {
  personagens: true,
  data: true,
  local: true,
  sobre: true,
  observacao: true,
  figurino: false,
};

/** "R$ 300", "R$300": valor em dinheiro digitado à mão vai para a equipe toda. */
const TEM_DINHEIRO = /r\$\s*\d|\br\$/i;

function normalizar(texto: string): string {
  return texto
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

/** A escolha inicial de foto de um personagem, a partir da sugestão do servidor. */
function escolhaSugerida(op: PersonagemDasOpcoes): Pick<PersonagemDoAviso, "fonte" | "ficha_id" | "ficha_nome" | "foto_url"> {
  const ficha = op.fichas.find((f) => f.foto_url);
  if (op.sugestao === "ficha" && ficha) {
    return { fonte: "ficha", ficha_id: ficha.id, ficha_nome: ficha.nome, foto_url: ficha.foto_url };
  }
  const cat = op.catalogo[0];
  if (op.sugestao === "catalogo" && cat) {
    return { fonte: "catalogo", ficha_id: null, ficha_nome: null, foto_url: cat.foto_url };
  }
  return { fonte: "nenhuma", ficha_id: null, ficha_nome: null, foto_url: null };
}

/**
 * Conteúdo inicial: o último aviso salvo (reabrir para avisar uma mudança) sobre os personagens
 * ATUAIS do evento — quem continua no evento mantém a foto e a observação do aviso anterior.
 */
function conteudoInicial(op: OpcoesDoAviso): ConteudoDoAviso {
  const ultimo = op.ultimo;
  const anteriores = new Map((ultimo?.personagens ?? []).map((p) => [normalizar(p.nome), p]));
  return {
    titulo: ultimo ? "Mudança no evento" : op.titulo_padrao,
    blocos: { ...BLOCOS_PADRAO, ...(ultimo?.blocos ?? {}) },
    sobre: ultimo ? ultimo.sobre : op.sobre_padrao,
    observacao: ultimo?.observacao ?? "",
    data_texto: op.data_texto,
    evento_titulo: op.evento_titulo,
    local_texto: op.local_texto,
    personagens: op.personagens.map((p) => {
      const antes = anteriores.get(normalizar(p.nome));
      return {
        nome: p.nome,
        quantidade: p.quantidade,
        observacao: antes?.observacao ?? "",
        ...(antes ? { fonte: antes.fonte, ficha_id: antes.ficha_id, ficha_nome: antes.ficha_nome, foto_url: antes.foto_url } : escolhaSugerida(p)),
      };
    }),
  };
}

export interface AvisarGrupoDialogProps {
  eventId: number;
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function AvisarGrupoDialog({ eventId, open, onOpenChange }: AvisarGrupoDialogProps) {
  const opcoes = useOpcoesAvisoGrupo(eventId, open);
  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-5xl">
        <DialogHeader>
          <DialogTitle>Avisar grupo</DialogTitle>
        </DialogHeader>
        {opcoes.isPending ? (
          <p className="py-8 text-center text-sm text-muted">Montando o aviso…</p>
        ) : opcoes.isError ? (
          <div className="space-y-3 py-4">
            <p className="text-sm text-red">Não foi possível carregar o aviso. Tente novamente.</p>
            <Button variant="outline" size="sm" onClick={() => void opcoes.refetch()}>
              Tentar novamente
            </Button>
          </div>
        ) : (
          <Editor key={opcoes.dataUpdatedAt} eventId={eventId} opcoes={opcoes.data} />
        )}
      </DialogContent>
    </Dialog>
  );
}

function Editor({ eventId, opcoes }: { eventId: number; opcoes: OpcoesDoAviso }) {
  const [conteudo, setConteudo] = useState<ConteudoDoAviso>(() => conteudoInicial(opcoes));
  const [previa, setPrevia] = useState<string | null>(null);
  const [desenhando, setDesenhando] = useState(true);
  const [semFoto, setSemFoto] = useState<string[]>([]);
  const [ampliada, setAmpliada] = useState<{ url: string; nome: string } | null>(null);
  const [status, setStatus] = useState<{ tom: "ok" | "erro"; texto: string } | null>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const fotosRef = useRef<FotosCarregadas>(new Map());
  const gravar = useGravarAvisoGrupo(eventId);
  const compartilhavel = useMemo(podeCompartilharArquivo, []);
  const limites = opcoes.limites;

  // Prévia ao vivo: redesenha 250 ms depois da última alteração.
  useEffect(() => {
    let cancelado = false;
    setDesenhando(true);
    const timer = window.setTimeout(async () => {
      const urls = conteudo.blocos.figurino
        ? conteudo.personagens.filter((p) => p.fonte !== "nenhuma" && p.foto_url).map((p) => p.foto_url as string)
        : [];
      const fotos = await carregarFotos(urls, fotosRef.current);
      const canvas = canvasRef.current;
      if (cancelado || !canvas) return;
      await renderizarAviso(canvas, conteudo, fotos);
      if (cancelado) return;
      setPrevia(canvas.toDataURL("image/png"));
      setSemFoto(
        conteudo.blocos.figurino
          ? conteudo.personagens.filter((p) => p.foto_url && p.fonte !== "nenhuma" && !fotos.get(p.foto_url)).map((p) => p.nome)
          : [],
      );
      setDesenhando(false);
    }, 250);
    return () => {
      cancelado = true;
      window.clearTimeout(timer);
    };
  }, [conteudo]);

  const alterar = (parcial: Partial<ConteudoDoAviso>) => {
    setStatus(null);
    setConteudo((c) => ({ ...c, ...parcial }));
  };
  const alterarPersonagem = (i: number, parcial: Partial<PersonagemDoAviso>) => {
    setStatus(null);
    setConteudo((c) => ({
      ...c,
      personagens: c.personagens.map((p, j) => (j === i ? { ...p, ...parcial } : p)),
    }));
  };
  const alternarBloco = (chave: BlocoDoAviso) =>
    alterar({ blocos: { ...conteudo.blocos, [chave]: !conteudo.blocos[chave] } });

  const textoTodo = [
    conteudo.titulo,
    conteudo.sobre,
    conteudo.observacao,
    conteudo.local_texto,
    ...conteudo.personagens.map((p) => p.observacao),
  ].join(" ");
  const temDinheiro = TEM_DINHEIRO.test(textoTodo);
  const tituloVazio = !conteudo.titulo.trim();
  const nomeDoArquivo = `aviso-evento-${eventId}.png`;

  const salvar = (depois: string) =>
    gravar.mutate(conteudo, {
      onSuccess: () => setStatus({ tom: "ok", texto: depois }),
      onError: (e) =>
        setStatus({ tom: "erro", texto: `A imagem saiu, mas não foi possível salvar o aviso no evento: ${e.message}` }),
    });

  // O PNG sai do canvas JÁ desenhado: a promessa nasce aqui, dentro do clique (Safari).
  const copiar = async () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const resultado = await copiarImagem(canvasParaPng(canvas), nomeDoArquivo);
    salvar(
      resultado === "copiada"
        ? "Imagem copiada e aviso salvo no evento. Cole no grupo do WhatsApp."
        : "Não foi possível copiar a imagem. Ela foi baixada para você enviar pelo WhatsApp; o aviso foi salvo no evento.",
    );
  };
  const compartilhar = async () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    if (await compartilharImagem(canvasParaPng(canvas), nomeDoArquivo)) {
      salvar("Aviso salvo no evento.");
    }
  };

  return (
    <>
      <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_minmax(0,420px)]">
        <div className="min-w-0 space-y-5">
          <section className="space-y-2">
            <label htmlFor="aviso-titulo" className="text-sm font-medium text-ink">
              Título
            </label>
            <Input
              id="aviso-titulo"
              value={conteudo.titulo}
              maxLength={limites.titulo}
              aria-invalid={tituloVazio}
              onChange={(e) => alterar({ titulo: e.target.value })}
            />
            <div className="flex flex-wrap gap-2">
              {TITULOS_RAPIDOS.map((t) => (
                <button
                  key={t}
                  type="button"
                  onClick={() => alterar({ titulo: t })}
                  className={cn(
                    "rounded-full border px-3 py-1 text-xs",
                    conteudo.titulo === t ? "border-accent bg-accent-soft text-ink" : "border-line text-muted hover:bg-surface-2",
                  )}
                >
                  {t}
                </button>
              ))}
            </div>
            {tituloVazio && <p className="text-xs text-red">Informe o título do aviso.</p>}
          </section>

          <section>
            <p className="mb-2 text-sm font-medium text-ink">O que vai na imagem</p>
            <div className="flex flex-wrap gap-x-4 gap-y-2">
              {BLOCOS.map((b) => (
                <label key={b.chave} className="flex items-center gap-2 text-sm text-ink">
                  <input
                    type="checkbox"
                    className="h-4 w-4"
                    checked={conteudo.blocos[b.chave]}
                    onChange={() => alternarBloco(b.chave)}
                  />
                  {b.rotulo}
                </label>
              ))}
            </div>
          </section>

          {(conteudo.blocos.data || conteudo.blocos.local) && (
            <section className="grid gap-3 sm:grid-cols-2">
              {conteudo.blocos.data && (
                <div className="space-y-1">
                  <label htmlFor="aviso-data" className="text-sm font-medium text-ink">
                    Quando
                  </label>
                  <Input id="aviso-data" value={conteudo.data_texto} maxLength={120} onChange={(e) => alterar({ data_texto: e.target.value })} />
                </div>
              )}
              {conteudo.blocos.local && (
                <div className="space-y-1">
                  <label htmlFor="aviso-local" className="text-sm font-medium text-ink">
                    Onde
                  </label>
                  <Input id="aviso-local" value={conteudo.local_texto} maxLength={500} onChange={(e) => alterar({ local_texto: e.target.value })} />
                </div>
              )}
            </section>
          )}

          {conteudo.blocos.sobre && (
            <CampoDeTexto
              id="aviso-sobre"
              rotulo="Sobre o evento"
              ajuda="Vem da descrição do evento, sem os dados da cliente. Edite o que a equipe precisa saber."
              valor={conteudo.sobre}
              limite={limites.sobre}
              linhas={4}
              onChange={(v) => alterar({ sobre: v })}
            />
          )}
          {conteudo.blocos.observacao && (
            <CampoDeTexto
              id="aviso-observacao"
              rotulo="Observação geral"
              ajuda="Ex.: casa cheia de câmeras, chegar pronto."
              valor={conteudo.observacao}
              limite={limites.observacao}
              linhas={2}
              onChange={(v) => alterar({ observacao: v })}
            />
          )}

          {conteudo.personagens.length > 0 && (conteudo.blocos.personagens || conteudo.blocos.figurino) && (
            <section className="space-y-3">
              <p className="text-sm font-medium text-ink">
                Personagens
                {conteudo.blocos.figurino && <span className="font-normal text-muted"> · toque na foto para ver grande</span>}
              </p>
              {conteudo.personagens.map((p, i) => (
                <PersonagemEditor
                  key={`${p.nome}-${i}`}
                  personagem={p}
                  opcao={opcoes.personagens[i]}
                  comFigurino={conteudo.blocos.figurino}
                  limiteObservacao={limites.observacao}
                  onChange={(parcial) => alterarPersonagem(i, parcial)}
                  onAmpliar={(url, nome) => setAmpliada({ url, nome })}
                />
              ))}
            </section>
          )}
        </div>

        <aside className="min-w-0 lg:sticky lg:top-0 lg:self-start">
          <p className="mb-2 text-sm font-medium text-ink">Prévia da imagem</p>
          <div className="relative max-h-[60vh] overflow-auto rounded-lg border border-line bg-surface-2 lg:max-h-[70vh]">
            {previa ? (
              <button type="button" className="block w-full" onClick={() => setAmpliada({ url: previa, nome: "Prévia do aviso" })}>
                <img src={previa} alt="Prévia da imagem do aviso" className="w-full" />
              </button>
            ) : (
              <p className="p-6 text-center text-sm text-muted">Desenhando a prévia…</p>
            )}
            {desenhando && previa && (
              <span className="absolute right-2 top-2 rounded bg-panel/90 px-2 py-0.5 text-xs text-muted">Atualizando…</span>
            )}
          </div>
          {temDinheiro && (
            <p className="mt-2 rounded-md border border-gold bg-gold-soft p-2 text-xs text-ink">
              Este texto tem valor em dinheiro. A imagem vai para a equipe toda.
            </p>
          )}
          {semFoto.length > 0 && (
            <p className="mt-2 text-xs text-muted">
              Foto indisponível para {semFoto.join(", ")}. A imagem sai com o quadro vazio; escolha outra foto.
            </p>
          )}
        </aside>
      </div>

      <canvas ref={canvasRef} className="hidden" aria-hidden="true" />

      <DialogFooter className="mt-4 flex-wrap gap-2">
        <p aria-live="polite" className={cn("mr-auto self-center text-sm", status?.tom === "erro" ? "text-red" : "text-green")}>
          {status?.texto ?? ""}
        </p>
        <Button
          variant="outline"
          size="sm"
          disabled={tituloVazio || gravar.isPending}
          onClick={() => salvar("Aviso salvo no evento.")}
        >
          Salvar aviso
        </Button>
        {compartilhavel && (
          <Button variant="outline" size="sm" disabled={tituloVazio || desenhando} onClick={() => void compartilhar()}>
            Compartilhar
          </Button>
        )}
        <Button size="sm" disabled={tituloVazio || desenhando || gravar.isPending} onClick={() => void copiar()}>
          {gravar.isPending ? "Salvando…" : "Copiar imagem"}
        </Button>
      </DialogFooter>

      <FotoAmpliada foto={ampliada} onFechar={() => setAmpliada(null)} />
    </>
  );
}

function CampoDeTexto(props: {
  id: string;
  rotulo: string;
  ajuda: string;
  valor: string;
  limite: number;
  linhas: number;
  onChange: (valor: string) => void;
}) {
  const { id, rotulo, ajuda, valor, limite, linhas, onChange } = props;
  return (
    <section className="space-y-1">
      <div className="flex items-baseline justify-between gap-2">
        <label htmlFor={id} className="text-sm font-medium text-ink">
          {rotulo}
        </label>
        <span className="text-xs tabular-nums text-muted">
          {valor.length}/{limite}
        </span>
      </div>
      <textarea
        id={id}
        rows={linhas}
        value={valor}
        maxLength={limite}
        placeholder={ajuda}
        onChange={(e) => onChange(e.target.value)}
        className="w-full rounded-md border border-line bg-panel p-2 text-sm text-ink"
      />
      {rotulo === "Sobre o evento" && <p className="text-xs text-muted">{ajuda}</p>}
    </section>
  );
}

const FONTES: { valor: FonteDaFoto | "outra"; rotulo: string }[] = [
  { valor: "ficha", rotulo: "Ficha" },
  { valor: "catalogo", rotulo: "Catálogo" },
  { valor: "outra", rotulo: "Outra ficha" },
  { valor: "nenhuma", rotulo: "Sem foto" },
];

const ORIGEM: Record<string, string> = {
  vaga: "Ligada à vaga",
  nome: "Mesmo nome",
  parecido: "Parecida",
};

/**
 * Miniatura de 320 px; se a variante não existir, o original; se nem ele, o quadro "Foto
 * indisponível" (no lugar do ícone de imagem quebrada, que parecia defeito da tela).
 */
function FotoComReserva({ url, alt, className }: { url: string; alt: string; className: string }) {
  const [tentativa, setTentativa] = useState(0);
  if (tentativa >= 2) {
    return (
      <span className={cn(className, "flex items-center justify-center p-1 text-center text-[10px] text-muted")}>
        Foto indisponível
      </span>
    );
  }
  const src = tentativa === 0 ? assetUrl(url, { largura: 320 }) : assetUrl(url);
  return <img src={src} alt={alt} loading="lazy" className={className} onError={() => setTentativa((t) => t + 1)} />;
}

function Miniatura(props: { url: string; nome: string; detalhe?: string; marcada: boolean; onEscolher: () => void; onAmpliar: () => void }) {
  const { url, nome, detalhe, marcada, onEscolher, onAmpliar } = props;
  return (
    <div className={cn("w-28 shrink-0 rounded-md border p-1", marcada ? "border-accent ring-2 ring-accent" : "border-line")}>
      <button type="button" onClick={onEscolher} aria-pressed={marcada} className="block w-full text-left">
        <FotoComReserva url={url} alt={nome} className="h-28 w-full rounded bg-surface-2 object-contain" />
        <span className="mt-1 line-clamp-2 block text-[11px] leading-tight text-ink">{nome}</span>
        {detalhe && <span className="block text-[10px] text-muted">{detalhe}</span>}
      </button>
      <button type="button" onClick={onAmpliar} className="mt-1 w-full rounded text-[11px] text-accent hover:underline">
        Ver grande
      </button>
    </div>
  );
}

function PersonagemEditor(props: {
  personagem: PersonagemDoAviso;
  opcao: PersonagemDasOpcoes | undefined;
  comFigurino: boolean;
  limiteObservacao: number;
  onChange: (parcial: Partial<PersonagemDoAviso>) => void;
  onAmpliar: (url: string, nome: string) => void;
}) {
  const { personagem: p, opcao, comFigurino, limiteObservacao, onChange, onAmpliar } = props;
  const sugeridas = new Set((opcao?.fichas ?? []).map((f) => f.id));
  const naOutra = p.fonte === "ficha" && p.ficha_id !== null && !sugeridas.has(p.ficha_id);
  const [aba, setAba] = useState<FonteDaFoto | "outra">(naOutra ? "outra" : p.fonte);
  const fichasComFoto = (opcao?.fichas ?? []).filter((f) => f.foto_url);
  const catalogo = opcao?.catalogo ?? [];
  const idObs = `obs-${normalizar(p.nome).replace(/ /g, "-")}`;

  const escolherAba = (valor: FonteDaFoto | "outra") => {
    setAba(valor);
    if (valor === "nenhuma") onChange({ fonte: "nenhuma", foto_url: null, ficha_id: null, ficha_nome: null });
    if (valor === "ficha" && fichasComFoto[0]) {
      const f = fichasComFoto[0];
      onChange({ fonte: "ficha", ficha_id: f.id, ficha_nome: f.nome, foto_url: f.foto_url });
    }
    if (valor === "catalogo" && catalogo[0]) {
      onChange({ fonte: "catalogo", ficha_id: null, ficha_nome: null, foto_url: catalogo[0].foto_url });
    }
  };

  return (
    <div className="rounded-lg border border-line bg-panel p-3">
      <div className="flex items-start gap-3">
        {comFigurino && p.fonte !== "nenhuma" && p.foto_url ? (
          <button type="button" onClick={() => onAmpliar(assetUrl(p.foto_url) ?? (p.foto_url as string), p.ficha_nome ?? p.nome)} className="shrink-0" aria-label={`Ver grande a foto de ${p.nome}`}>
            <FotoComReserva url={p.foto_url} alt="" className="h-24 w-20 rounded bg-surface-2 object-contain sm:h-32 sm:w-28" />
          </button>
        ) : null}
        <div className="min-w-0 flex-1 space-y-2">
          <p className="font-semibold text-ink">{nomeComQuantidade(p)}</p>
          {comFigurino && (
            <p className="text-xs text-muted">
              {p.fonte === "ficha" && p.ficha_nome ? `Figurino: ${p.ficha_nome}` : p.fonte === "catalogo" ? "Foto do catálogo" : "Sem foto do figurino"}
            </p>
          )}
          <div>
            <label htmlFor={idObs} className="sr-only">
              Observação de {p.nome}
            </label>
            <Input
              id={idObs}
              value={p.observacao}
              maxLength={limiteObservacao}
              placeholder="Observação. Ex.: tem que ser o Dornelles; figurino com saia vermelha"
              onChange={(e) => onChange({ observacao: e.target.value })}
            />
          </div>
        </div>
      </div>

      {comFigurino && (
        <div className="mt-3 space-y-2">
          <div role="radiogroup" aria-label={`Foto de ${p.nome}`} className="flex flex-wrap gap-1">
            {FONTES.map((f) => (
              <button
                key={f.valor}
                type="button"
                role="radio"
                aria-checked={aba === f.valor}
                onClick={() => escolherAba(f.valor)}
                className={cn(
                  "rounded-md border px-2.5 py-1 text-xs",
                  aba === f.valor ? "border-accent bg-accent-soft text-ink" : "border-line text-muted hover:bg-surface-2",
                )}
              >
                {f.rotulo}
              </button>
            ))}
          </div>
          {aba === "ficha" &&
            (fichasComFoto.length ? (
              <div className="flex gap-2 overflow-x-auto pb-1">
                {fichasComFoto.map((f) => (
                  <Miniatura
                    key={f.id}
                    url={f.foto_url as string}
                    nome={f.nome}
                    detalhe={ORIGEM[f.origem]}
                    marcada={p.fonte === "ficha" && p.ficha_id === f.id}
                    onEscolher={() => onChange({ fonte: "ficha", ficha_id: f.id, ficha_nome: f.nome, foto_url: f.foto_url })}
                    onAmpliar={() => onAmpliar(assetUrl(f.foto_url) ?? (f.foto_url as string), f.nome)}
                  />
                ))}
              </div>
            ) : (
              <p className="text-xs text-muted">Nenhuma ficha com foto encontrada para este personagem. Use Outra ficha.</p>
            ))}
          {aba === "catalogo" &&
            (catalogo.length ? (
              <div className="flex gap-2 overflow-x-auto pb-1">
                {catalogo.map((c) => (
                  <Miniatura
                    key={c.foto_url}
                    url={c.foto_url}
                    nome={c.nome}
                    marcada={p.fonte === "catalogo" && p.foto_url === c.foto_url}
                    onEscolher={() => onChange({ fonte: "catalogo", ficha_id: null, ficha_nome: null, foto_url: c.foto_url })}
                    onAmpliar={() => onAmpliar(assetUrl(c.foto_url) ?? c.foto_url, c.nome)}
                  />
                ))}
              </div>
            ) : (
              <p className="text-xs text-muted">Nenhuma foto deste personagem no catálogo.</p>
            ))}
          {aba === "outra" && (
            <OutraFicha
              fichaId={naOutra ? p.ficha_id : null}
              onEscolher={(id, nome, foto) => onChange({ fonte: "ficha", ficha_id: id, ficha_nome: nome, foto_url: foto })}
            />
          )}
        </div>
      )}
    </div>
  );
}

/** Busca em todas as fichas com foto ("Papai Noel Russo" no lugar do tradicional). */
function OutraFicha({ fichaId, onEscolher }: { fichaId: number | null; onEscolher: (id: number, nome: string, foto: string) => void }) {
  const fichas = useFigurinoSheets();
  const comFoto = useMemo(
    () => (fichas.data?.items ?? []).filter((f) => f.photo_url && /^\/(uploads|catalogo\/midia)\//.test(f.photo_url)),
    [fichas.data],
  );
  const options: ComboboxOption[] = useMemo(
    () => comFoto.map((f) => ({ value: String(f.id), label: f.character_name, imageUrl: assetUrl(f.photo_url as string, { largura: 128 }) })),
    [comFoto],
  );
  return (
    <Combobox
      aria-label="Buscar ficha de figurino"
      options={options}
      value={fichaId !== null ? String(fichaId) : null}
      loading={fichas.isPending}
      placeholder="Busque pelo nome da ficha"
      emptyMessage="Nenhuma ficha encontrada."
      onChange={(valor) => {
        const f = comFoto.find((x) => String(x.id) === valor);
        if (f && f.photo_url) onEscolher(f.id, f.character_name, f.photo_url);
      }}
    />
  );
}
