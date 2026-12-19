import {
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type KeyboardEvent,
  type MouseEvent,
  type ReactNode,
} from "react";
import { useNavigate } from "react-router-dom";
import {
  Calculator,
  CalendarDays,
  Drama,
  FileText,
  LayoutGrid,
  MessageCircle,
  Scissors,
  Search,
  Shirt,
  Sparkles,
  Store,
  User,
  UserCog,
  X,
} from "lucide-react";
import { assetUrl } from "@manto/api-client";
import { AvatarThumb, Badge, Skeleton, cn, estaComoAppInstalado } from "@manto/ui";
import { useBuscaGeral, type FormaDaMiniatura, type GrupoDaBusca } from "../../lib/busca";
import {
  gravarRecente,
  lerRecentes,
  limparRecentes,
  type Recente,
} from "../../lib/buscaRecentes";
import { buscarTelas, linhasDoMenu, normalizarBusca } from "../../lib/navigation";
import type { AuthUser } from "../../lib/types";

/** Quantas linhas um grupo mostra (o mesmo teto do servidor). */
const POR_GRUPO = 5;

const ICONE_DO_TIPO: Record<string, ReactNode> = {
  eventos: <CalendarDays />,
  clientes: <User />,
  talentos: <Drama />,
  figurinos: <Shirt />,
  orcamentos: <Calculator />,
  pre_contratos: <FileText />,
  conversas: <MessageCircle />,
  temas: <Sparkles />,
  fornecedores: <Store />,
  usuarios: <UserCog />,
  pedidos: <Scissors />,
  telas: <LayoutGrid />,
};

/** O nome de cada tipo na frase "Busque por…", no singular. */
const NOME_DO_TIPO: Record<string, string> = {
  eventos: "evento",
  clientes: "cliente",
  talentos: "talento",
  figurinos: "figurino",
  orcamentos: "orçamento",
  pre_contratos: "pré-contrato",
  conversas: "conversa",
  temas: "tema",
  fornecedores: "fornecedor",
  usuarios: "usuário",
  pedidos: "pedido de figurino",
};

/** O módulo que a linha "Ver todos em …" abre. */
const MODULO_DO_TIPO: Record<string, string> = {
  eventos: "Agenda",
  clientes: "Clientes",
  talentos: "Talentos",
  figurinos: "Figurinos",
  conversas: "Conversas",
  temas: "Catálogo",
  fornecedores: "Fornecedores",
};

const DIAS = ["dom", "seg", "ter", "qua", "qui", "sex", "sáb"];

/** `2026-12-19T15:00:00` → "sáb, 19/12 · 15:00" (com o ano quando não é o de hoje). */
function formatarQuando(iso: string | null | undefined): string {
  const partes = /^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2}))?/.exec(iso ?? "");
  if (!partes) return "";
  const [, ano, mes, dia, hora, minuto] = partes;
  // Montada à mão: `new Date("2026-12-19")` é lida como UTC e cairia no dia anterior.
  const data = new Date(Number(ano), Number(mes) - 1, Number(dia));
  const comAno = data.getFullYear() === new Date().getFullYear() ? "" : `/${ano}`;
  const texto = `${DIAS[data.getDay()]}, ${dia}/${mes}${comAno}`;
  return hora ? `${texto} · ${hora}:${minuto}` : texto;
}

/**
 * O texto com os trechos que casaram em destaque. A comparação ignora acento e caixa, como a
 * busca: cada letra do original é normalizada sozinha, para o destaque cair nas letras certas.
 */
function destacar(texto: string, palavras: string[]): ReactNode {
  if (!texto || palavras.length === 0) return texto;
  const letras = Array.from(texto);
  const normais = letras.map((letra) => normalizarBusca(letra) || letra.toLowerCase());
  const corrido = normais.join("");
  // Letra que vira duas ao normalizar não existe em pt-BR; se aparecer, não destaca nada.
  if (corrido.length !== letras.length) return texto;
  const marcada = new Array<boolean>(letras.length).fill(false);
  for (const palavra of palavras) {
    if (!palavra) continue;
    let de = corrido.indexOf(palavra);
    while (de !== -1) {
      for (let i = de; i < de + palavra.length; i += 1) marcada[i] = true;
      de = corrido.indexOf(palavra, de + palavra.length);
    }
  }
  if (!marcada.includes(true)) return texto;
  const pedacos: ReactNode[] = [];
  let inicio = 0;
  for (let i = 1; i <= letras.length; i += 1) {
    if (i < letras.length && marcada[i] === marcada[inicio]) continue;
    const trecho = letras.slice(inicio, i).join("");
    pedacos.push(
      marcada[inicio] ? (
        // Cor e peso, sem caixa: o fundo de um `<mark>` segue a métrica da fonte e fica alto demais
        // sobre a letra, o que numa linha de 14 px parece um borrão fora do lugar.
        <mark key={inicio} className="bg-transparent font-semibold text-accent">
          {trecho}
        </mark>
      ) : (
        trecho
      ),
    );
    inicio = i;
  }
  return pedacos;
}

/** As palavras do termo, como a busca as lê (sem acento, minúsculas; "#" e pontuação de fora). */
function palavrasDe(termo: string): string[] {
  return normalizarBusca(termo)
    .split(/\s+/)
    .map((palavra) => palavra.replace(/^#/, ""))
    .filter(Boolean);
}

/** Uma linha que a pessoa pode abrir: resultado, tela, recente ou "Ver todos". */
interface Opcao {
  chave: string;
  tipo: string;
  titulo: string;
  contexto: string;
  href: string;
  externo?: boolean;
  quando?: string | null;
  numero?: string | null;
  selos: string[];
  miniatura: { forma: FormaDaMiniatura; url: string | null };
  motivo?: string | null;
  icone?: ReactNode;
  /** O que guardar em "Recentes" ao abrir (as linhas "Ver todos" não guardam nada). */
  recente?: Recente;
  /** Linha "Ver todos em …": o texto já vem pronto em `titulo`. */
  verTodos?: boolean;
}

interface GrupoNaTela {
  tipo: string;
  rotulo: string;
  opcoes: Opcao[];
  /** Quantos resultados ficaram de fora quando não há lista para abrir ("e mais N"). */
  aMais: number;
}

function Miniatura({ opcao }: { opcao: Opcao }) {
  const icone = opcao.icone ?? ICONE_DO_TIPO[opcao.tipo] ?? <Search />;
  if (opcao.miniatura.forma === "icone") {
    return (
      <span
        aria-hidden
        className="flex h-9 w-9 flex-none items-center justify-center rounded-md bg-surface-2 text-muted [&>svg]:h-4 [&>svg]:w-4"
      >
        {icone}
      </span>
    );
  }
  const redonda = opcao.miniatura.forma === "redonda";
  return (
    <AvatarThumb
      src={assetUrl(opcao.miniatura.url, { largura: 128 }) ?? null}
      name={redonda ? opcao.titulo : null}
      shape={redonda ? "circle" : "square"}
      size="md"
      fallbackIcon={
        redonda ? undefined : <span className="[&>svg]:h-4 [&>svg]:w-4">{icone}</span>
      }
    />
  );
}

export interface BuscaGeralProps {
  user: AuthUser;
  /** A camada está aberta? Fechada, o componente segue montado (o foco do iPhone depende disso). */
  aberta: boolean;
  fechar: () => void;
}

/**
 * Busca geral (feature 395): um campo que encontra evento, cliente, talento, figurino e o resto.
 *
 * Quem decide o que cada pessoa encontra é o servidor (`GET /api/busca`); aqui só se desenha o que
 * veio. O grupo "Telas" é a exceção: sai do menu que a pessoa já vê (`buscarTelas`), no navegador,
 * e entra na mesma ordem de qualidade dos grupos do servidor.
 */
export function BuscaGeral({ user, aberta, fechar }: BuscaGeralProps) {
  const navigate = useNavigate();
  const idBase = useId();
  const campo = useRef<HTMLInputElement>(null);
  const [texto, setTexto] = useState("");
  const [ativo, setAtivo] = useState(0);
  const [recentes, setRecentes] = useState<Recente[]>([]);
  // A rolagem só acompanha a linha ativa quando ela mudou pelo teclado; pelo mouse a lista
  // andaria sozinha debaixo do cursor.
  const peloTeclado = useRef(false);
  const { data, isError, refetch, esperando } = useBuscaGeral(texto, aberta);

  // Com "Ver como" ligado os Recentes ficam de fora: não se mistura o que um papel abriu com a
  // tela de outro.
  const usaRecentes = !user.impersonating;
  // Os papéis de quem gravou: mudou o papel da pessoa, os recentes antigos não aparecem mais (a
  // linha guardada pode trazer o que o papel novo não vê, como o nome da cliente no evento).
  const papeis = [...user.roles].sort().join(",");
  useEffect(() => {
    if (aberta) setRecentes(usaRecentes ? lerRecentes(user.id, papeis) : []);
    // Fechou: a próxima abertura começa do campo vazio.
    else setTexto("");
  }, [aberta, usaRecentes, user.id, papeis]);

  const limpo = texto.trim();
  const telasDoMenu = useMemo(() => linhasDoMenu(user), [user]);

  const grupos = useMemo<GrupoNaTela[]>(() => {
    const tipos = data?.tipos ?? [];
    if (limpo === "") {
      // Recente de um tipo que a pessoa não recebe mais (ou de uma tela que saiu do menu) some.
      const validos = recentes.filter((r) =>
        r.tipo === "telas" ? telasDoMenu.some((t) => t.href === r.href) : tipos.includes(r.tipo),
      );
      if (validos.length === 0) return [];
      return [
        {
          tipo: "recentes",
          rotulo: "Recentes",
          aMais: 0,
          opcoes: validos.map((r) => ({
            chave: `recente:${r.tipo}:${r.id}`,
            tipo: r.tipo,
            titulo: r.titulo,
            contexto: r.contexto,
            href: r.href,
            externo: r.externo,
            quando: r.quando,
            numero: r.numero,
            selos: [],
            miniatura: r.miniatura ?? { forma: "icone", url: null },
            icone: r.tipo === "telas" ? telasDoMenu.find((t) => t.href === r.href)?.icon : undefined,
            recente: r,
          })),
        },
      ];
    }

    const achadas = buscarTelas(user, limpo);
    const comOrdem: Array<{ melhor: number; grupo: GrupoNaTela }> = [];
    if (achadas.length > 0) {
      comOrdem.push({
        melhor: achadas[0].qualidade,
        grupo: {
          tipo: "telas",
          rotulo: "Telas",
          aMais: Math.max(0, achadas.length - POR_GRUPO),
          opcoes: achadas.slice(0, POR_GRUPO).map((tela) => {
            const opcao: Opcao = {
              chave: `telas:${tela.key}`,
              tipo: "telas",
              titulo: tela.label,
              contexto: "",
              href: tela.href,
              externo: tela.external,
              selos: [],
              miniatura: { forma: "icone", url: null },
              icone: tela.icon,
            };
            opcao.recente = {
              tipo: "telas",
              id: tela.key,
              titulo: tela.label,
              contexto: "",
              href: tela.href,
              externo: tela.external,
            };
            return opcao;
          }),
        },
      });
    }
    for (const grupo of data?.grupos ?? []) {
      comOrdem.push({ melhor: grupo.melhor, grupo: grupoDoServidor(grupo) });
    }
    // `sort` é estável: no empate, Telas e depois a ordem que o servidor mandou.
    return comOrdem.sort((a, b) => a.melhor - b.melhor).map((item) => item.grupo);
  }, [data, limpo, recentes, telasDoMenu, user]);

  const opcoes = useMemo(() => grupos.flatMap((grupo) => grupo.opcoes), [grupos]);
  const chaves = opcoes.map((opcao) => opcao.chave).join("|");
  useEffect(() => {
    setAtivo(0);
  }, [chaves]);
  useEffect(() => {
    if (!peloTeclado.current) return;
    peloTeclado.current = false;
    document.getElementById(`${idBase}-${ativo}`)?.scrollIntoView({ block: "nearest" });
  }, [ativo, idBase]);

  const abrir = (opcao: Opcao) => {
    if (opcao.recente && usaRecentes) gravarRecente(user.id, papeis, opcao.recente);
    if (!opcao.externo) navigate(opcao.href);
    // O catálogo público é outra SPA. No app instalado "outra aba" vira uma janela sem saída:
    // abre na mesma (feature 320), como o item do menu.
    else if (estaComoAppInstalado()) window.location.assign(opcao.href);
    else window.open(opcao.href, "_blank", "noopener");
    fechar();
  };

  const aoClicar = (opcao: Opcao) => (event: MouseEvent<HTMLAnchorElement>) => {
    // Ctrl/⌘+clique e o botão do meio abrem em outra aba, como qualquer link.
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.button !== 0) return;
    event.preventDefault();
    abrir(opcao);
  };

  const aoTeclar = (event: KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      if (opcoes.length === 0) return;
      const passo = event.key === "ArrowDown" ? 1 : -1;
      peloTeclado.current = true;
      setAtivo((atual) => (atual + passo + opcoes.length) % opcoes.length);
    } else if (event.key === "Enter") {
      const escolhida = opcoes[ativo];
      if (!escolhida) return;
      event.preventDefault();
      abrir(escolhida);
    }
  };

  const palavras = palavrasDe(limpo);
  const semResultado = limpo !== "" && opcoes.length === 0;
  const nomes = [...(data?.tipos ?? []).map((tipo) => NOME_DO_TIPO[tipo]).filter(Boolean), "tela"];
  const visiveis = nomes.length > 5 ? [...nomes.slice(0, 4), "tela"] : nomes;
  const dica =
    visiveis.length > 1
      ? `Busque por ${visiveis.slice(0, -1).join(", ")} ou ${visiveis[visiveis.length - 1]}.`
      : "Busque por uma tela do sistema.";

  let indice = -1;
  return (
    <>
      <div className="flex items-center gap-1 border-b border-line px-3 py-2 lg:px-4 lg:py-3">
        <label className="relative flex min-w-0 flex-1 items-center">
          <span className="sr-only">Buscar no sistema</span>
          <Search aria-hidden className="pointer-events-none absolute left-3 h-4 w-4 text-muted" />
          <input
            ref={campo}
            role="combobox"
            aria-expanded={opcoes.length > 0}
            aria-controls={`${idBase}-lista`}
            aria-activedescendant={opcoes[ativo] ? `${idBase}-${ativo}` : undefined}
            aria-autocomplete="list"
            type="text"
            inputMode="search"
            enterKeyHint="search"
            autoComplete="off"
            autoCorrect="off"
            autoCapitalize="none"
            spellCheck={false}
            maxLength={200}
            value={texto}
            onChange={(event) => setTexto(event.target.value)}
            onKeyDown={aoTeclar}
            placeholder="Buscar…"
            // 16 px no celular: abaixo disso o iPhone dá zoom na página ao focar o campo.
            className="h-11 w-full rounded-md border border-line bg-bg pl-9 pr-10 text-base text-ink placeholder:text-muted focus:border-accent focus:outline-none lg:text-sm"
          />
          {texto !== "" && (
            <button
              type="button"
              onClick={() => {
                setTexto("");
                campo.current?.focus();
              }}
              aria-label="Limpar busca"
              title="Limpar busca"
              className="absolute right-0 flex h-11 w-11 items-center justify-center rounded-md text-muted hover:text-ink"
            >
              <X className="h-4 w-4" aria-hidden />
            </button>
          )}
        </label>
        <button
          type="button"
          onClick={fechar}
          aria-label="Fechar busca"
          className="flex h-11 shrink-0 items-center rounded-md px-3 text-sm font-medium text-accent hover:bg-surface-2 lg:hidden"
        >
          Fechar
        </button>
        <kbd className="ml-2 hidden shrink-0 rounded border border-line px-1.5 py-0.5 font-sans text-[11px] text-muted lg:block">
          Esc
        </kbd>
      </div>
      {/* Um fio de progresso: a lista anterior fica na tela enquanto a nova não chega. */}
      <div
        aria-hidden
        className={cn(
          "h-0.5 bg-accent/60 motion-reduce:animate-none",
          esperando ? "animate-pulse opacity-100" : "opacity-0",
        )}
      />

      <div
        id={`${idBase}-lista`}
        role="listbox"
        aria-label="Resultados da busca"
        className="min-h-0 flex-1 overflow-y-auto overscroll-contain pb-[max(0.5rem,env(safe-area-inset-bottom))]"
      >
        {grupos.map((grupo) => (
          <div key={grupo.tipo} role="group" aria-labelledby={`${idBase}-g-${grupo.tipo}`}>
            <div className="flex min-h-9 items-center justify-between gap-2 px-4 pt-3">
              <h3
                id={`${idBase}-g-${grupo.tipo}`}
                className="text-[11px] font-semibold uppercase tracking-wider text-muted"
              >
                {grupo.rotulo}
              </h3>
              {grupo.tipo === "recentes" && (
                <button
                  type="button"
                  onClick={() => {
                    limparRecentes(user.id);
                    setRecentes([]);
                    campo.current?.focus();
                  }}
                  className="-mr-2 flex h-9 items-center rounded-md px-2 text-xs font-medium text-accent hover:bg-surface-2"
                >
                  Limpar recentes
                </button>
              )}
            </div>
            {grupo.opcoes.map((opcao) => {
              indice += 1;
              const posicao = indice;
              const naSegundaLinha = [
                formatarQuando(opcao.quando),
                opcao.contexto,
                opcao.motivo ?? "",
              ].filter(Boolean);
              return (
                <a
                  key={opcao.chave}
                  id={`${idBase}-${posicao}`}
                  role="option"
                  aria-selected={posicao === ativo}
                  tabIndex={-1}
                  href={opcao.href}
                  target={opcao.externo ? "_blank" : undefined}
                  rel={opcao.externo ? "noopener" : undefined}
                  onClick={aoClicar(opcao)}
                  onMouseMove={() => {
                    if (posicao !== ativo) setAtivo(posicao);
                  }}
                  className={cn(
                    "flex items-center gap-3 px-4 py-2",
                    opcao.verTodos ? "min-h-11 text-sm font-medium text-accent" : "min-h-14",
                    posicao === ativo && "bg-surface-2",
                  )}
                >
                  {opcao.verTodos ? (
                    opcao.titulo
                  ) : (
                    <>
                      <Miniatura opcao={opcao} />
                      <span className="min-w-0 flex-1">
                        <span className="flex min-w-0 items-center gap-2">
                          <span className="truncate text-sm font-medium text-ink">
                            {destacar(opcao.titulo, palavras)}
                          </span>
                          {opcao.selos.map((selo) => (
                            <Badge
                              key={selo}
                              tone={selo === "Cancelado" ? "red" : "neutral"}
                              className="shrink-0"
                            >
                              {selo}
                            </Badge>
                          ))}
                        </span>
                        {naSegundaLinha.length > 0 && (
                          <span className="block truncate text-xs text-muted">
                            {naSegundaLinha.map((parte, i) => (
                              <span key={parte}>
                                {i > 0 && " · "}
                                {parte === opcao.contexto ? destacar(parte, palavras) : parte}
                              </span>
                            ))}
                          </span>
                        )}
                      </span>
                      {opcao.numero && (
                        <span className="shrink-0 rounded-md bg-surface-2 px-1.5 py-0.5 text-xs font-semibold tabular-nums text-muted">
                          {destacar(opcao.numero, palavras)}
                        </span>
                      )}
                    </>
                  )}
                </a>
              );
            })}
            {grupo.aMais > 0 && (
              <p className="px-4 pb-1 pt-1 text-xs text-muted">e mais {grupo.aMais}</p>
            )}
          </div>
        ))}

        {/* Primeira resposta de um termo: três linhas de esqueleto no lugar de uma tela vazia. */}
        {limpo !== "" && esperando && !data?.grupos.length && !isError && (
          <div className="space-y-3 px-4 py-3" aria-hidden>
            {[0, 1, 2].map((n) => (
              <div key={n} className="flex items-center gap-3">
                <Skeleton className="h-9 w-9 rounded-md" />
                <div className="flex-1 space-y-1.5">
                  <Skeleton className="h-3.5 w-2/3" />
                  <Skeleton className="h-3 w-1/3" />
                </div>
              </div>
            ))}
          </div>
        )}

        {isError && limpo !== "" && !esperando && (
          <div className="px-4 py-4 text-sm text-ink" role="alert">
            <p>Não foi possível buscar. Tente novamente.</p>
            <button
              type="button"
              onClick={() => void refetch()}
              className="mt-2 flex h-11 items-center rounded-md border border-line px-3 text-sm font-medium text-ink hover:bg-surface-2"
            >
              Tentar novamente
            </button>
          </div>
        )}

        {semResultado && !esperando && !isError && (
          <p className="px-4 pt-4 text-sm text-ink" role="status">
            {limpo.length < (data?.minimo ?? 2)
              ? `Digite ao menos ${data?.minimo ?? 2} caracteres.`
              : `Nenhum resultado encontrado para “${limpo}”.`}
          </p>
        )}

        {(limpo === "" || (semResultado && !esperando)) && (
          <div className="space-y-1 px-4 py-4 text-xs text-muted">
            <p>{dica}</p>
            <p>Use #1574 para abrir um evento pelo número e 22/08 para ver os eventos do dia.</p>
          </div>
        )}
      </div>

      <div className="hidden items-center gap-4 border-t border-line px-4 py-2 text-[11px] text-muted lg:flex">
        <span>↑ ↓ para escolher</span>
        <span>Enter para abrir</span>
        <span>Esc para fechar</span>
      </div>
    </>
  );
}

/** Um grupo do servidor nas linhas da tela, com a linha "Ver todos" quando há lista para abrir. */
function grupoDoServidor(grupo: GrupoDaBusca): GrupoNaTela {
  const opcoes: Opcao[] = grupo.itens.map((linha) => ({
    chave: `${linha.tipo}:${linha.id}`,
    tipo: linha.tipo,
    titulo: linha.titulo,
    contexto: linha.contexto,
    href: linha.href,
    quando: linha.quando,
    numero: linha.numero,
    selos: linha.selos,
    miniatura: linha.miniatura,
    motivo: linha.motivo,
    recente: {
      tipo: linha.tipo,
      id: linha.id,
      titulo: linha.titulo,
      contexto: linha.contexto,
      href: linha.href,
      numero: linha.numero,
      quando: linha.quando,
      miniatura: linha.miniatura,
    },
  }));
  const fora = grupo.total - grupo.itens.length;
  const modulo = MODULO_DO_TIPO[grupo.tipo];
  if (fora > 0 && grupo.ver_todos && modulo) {
    opcoes.push({
      chave: `${grupo.tipo}:ver-todos`,
      tipo: grupo.tipo,
      titulo: `Ver todos em ${modulo}`,
      contexto: "",
      href: grupo.ver_todos,
      selos: [],
      miniatura: { forma: "icone", url: null },
      verTodos: true,
    });
    return { tipo: grupo.tipo, rotulo: grupo.rotulo, opcoes, aMais: 0 };
  }
  return { tipo: grupo.tipo, rotulo: grupo.rotulo, opcoes, aMais: Math.max(0, fora) };
}
