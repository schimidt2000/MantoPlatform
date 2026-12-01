import { Button, Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { formatBRL } from "@manto/money";
import type { CoralAplicado, CoralSelecao, CoralTabela, CoralTecnica } from "../../lib/orcamento";

function brl(v: number): string {
  return `R$ ${formatBRL(v)}`;
}

/**
 * Feature 362 — card "Coral terceirizado" da calculadora. O coral é um pacote do fornecedor (cantores + produtor e
 * diretor) com a parte técnica opcional; o preço é UM valor por apresentação, com markup próprio, e soma fora do
 * markup da fórmula (como o produto de tabela). O preço exibido é sempre o que o SERVIDOR resolveu (`aplicado`):
 * enquanto a resposta não chega, a linha diz "calculando…" em vez de chutar a conta no navegador.
 */
export function CoralCard({
  tabela,
  selecao,
  aplicado,
  calculando = false,
  onChange,
}: {
  tabela: CoralTabela;
  selecao: CoralSelecao | null;
  aplicado: CoralAplicado | null | undefined;
  calculando?: boolean;
  onChange: (selecao: CoralSelecao | null) => void;
}) {
  const { min_cantores: minimo, max_cantores: maximo } = tabela;
  const padrao = Math.min(Math.max(12, minimo), maximo);

  const mudarCantores = (delta: number) => {
    if (!selecao) return;
    onChange({ ...selecao, cantores: Math.min(maximo, Math.max(minimo, selecao.cantores + delta)) });
  };
  const mudarTecnica = (tecnica: CoralTecnica) => selecao && onChange({ ...selecao, tecnica });
  const casado =
    aplicado && selecao && aplicado.cantores === selecao.cantores && aplicado.tecnica === selecao.tecnica
      ? aplicado
      : null;

  return (
    <Card>
      <CardHeader>
        <CardTitle>Coral terceirizado</CardTitle>
        <p className="text-xs text-muted">
          Pacote do fornecedor, com produtor e diretor inclusos. Um valor por apresentação, com markup{" "}
          {String(tabela.markup).replace(".", ",")}, somado fora do markup dos personagens. De {minimo} a {maximo}{" "}
          cantores.
        </p>
      </CardHeader>
      <CardContent className="space-y-3">
        {!selecao ? (
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={!tabela.ativo}
            onClick={() => onChange({ cantores: padrao, tecnica: "manto" })}
          >
            Incluir coral
          </Button>
        ) : (
          <>
            <div>
              <p className="mb-1 block text-xs font-medium text-muted" id="coral-cantores">
                Cantores
              </p>
              <div className="flex items-center gap-2" role="group" aria-labelledby="coral-cantores">
                <Button
                  type="button"
                  size="sm"
                  variant="outline"
                  className="h-11 w-11 text-lg"
                  aria-label="Um cantor a menos"
                  disabled={selecao.cantores <= minimo}
                  onClick={() => mudarCantores(-1)}
                >
                  −
                </Button>
                <span className="w-10 text-center text-lg font-semibold tabular-nums text-ink" aria-live="polite">
                  {selecao.cantores}
                </span>
                <Button
                  type="button"
                  size="sm"
                  variant="outline"
                  className="h-11 w-11 text-lg"
                  aria-label="Um cantor a mais"
                  disabled={selecao.cantores >= maximo}
                  onClick={() => mudarCantores(1)}
                >
                  +
                </Button>
              </div>
            </div>

            <div>
              <p className="mb-1 block text-xs font-medium text-muted">Microfones, pedestais e retornos</p>
              <div className="flex flex-wrap gap-2">
                <Button
                  type="button"
                  size="sm"
                  variant={selecao.tecnica === "manto" ? "default" : "outline"}
                  aria-pressed={selecao.tecnica === "manto"}
                  onClick={() => mudarTecnica("manto")}
                >
                  Por nossa conta
                </Button>
                <Button
                  type="button"
                  size="sm"
                  variant={selecao.tecnica === "cliente" ? "default" : "outline"}
                  aria-pressed={selecao.tecnica === "cliente"}
                  onClick={() => mudarTecnica("cliente")}
                >
                  Por conta da contratante
                </Button>
              </div>
            </div>

            <div className="flex items-start justify-between gap-2 rounded-md border border-line bg-surface-2 px-3 py-2 text-sm">
              <div className="min-w-0">
                <p className="text-ink">
                  🎶 <span className="font-medium">Coral — {selecao.cantores} cantores</span>
                  {casado ? (
                    <>
                      : <span className="whitespace-nowrap font-semibold">{brl(casado.preco)}</span>
                    </>
                  ) : (
                    <span className="text-muted">{calculando ? " — calculando…" : " — não calculado (veja o erro abaixo)"}</span>
                  )}
                </p>
                {casado && (
                  <p className="text-xs text-muted">
                    Custo {brl(casado.custo)}
                    {casado.tecnica === "manto" ? ` (técnica ${brl(casado.tecnica_valor)})` : " (técnica da contratante)"} ×{" "}
                    {String(casado.markup).replace(".", ",")}
                  </p>
                )}
              </div>
              <Button type="button" size="sm" variant="ghost" onClick={() => onChange(null)}>
                Remover
              </Button>
            </div>
          </>
        )}
        {!tabela.ativo && !selecao && (
          <p className="text-xs text-muted">O coral está desligado nas Configurações de Preços.</p>
        )}
      </CardContent>
    </Card>
  );
}
