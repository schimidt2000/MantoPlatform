import type { ReactNode } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { MoneyInput } from "@manto/money";
import type { CoralTabela } from "../../lib/orcamento";
import { INPUT_PRECOS } from "./PriceTable";

const LABEL = "mb-1 block text-xs font-medium text-muted";

// Fora do componente de propósito: definido dentro, cada render criaria um tipo novo e o input perderia o foco.
function Campo({
  campo,
  rotulo,
  ajuda,
  erro,
  children,
}: {
  campo: keyof CoralTabela;
  rotulo: string;
  ajuda?: string;
  erro?: string;
  children: ReactNode;
}) {
  return (
    <div>
      <label htmlFor={`coral-${campo}`} className={LABEL}>
        {rotulo}
      </label>
      {children}
      {erro ? <p className="mt-1 text-xs text-red">{erro}</p> : ajuda && <p className="mt-1 text-xs text-muted">{ajuda}</p>}
    </div>
  );
}

/**
 * Feature 362 — tabela do coral terceirizado em Configurações de Preços. O servidor valida campo a campo
 * (`coral.<campo>`) e os erros voltam destacados no próprio campo.
 */
export function CoralConfigCard({
  coral,
  erros,
  onChange,
}: {
  coral: CoralTabela;
  erros: Record<string, string>;
  onChange: (coral: CoralTabela) => void;
}) {
  const set = <K extends keyof CoralTabela>(campo: K, valor: CoralTabela[K]) => onChange({ ...coral, [campo]: valor });
  const erro = (campo: keyof CoralTabela) => erros[`coral.${campo}`];

  const dinheiro = (campo: "cache_por_cantor" | "fixo_producao" | "microfone" | "pedestal" | "retorno") => (
    <MoneyInput
      id={`coral-${campo}`}
      className={INPUT_PRECOS}
      aria-invalid={Boolean(erros[`coral.${campo}`])}
      value={coral[campo]}
      onValueChange={(v) => set(campo, v)}
    />
  );
  const numero = (campo: "min_cantores" | "max_cantores" | "retornos_qtd" | "markup", step = "1") => (
    <input
      id={`coral-${campo}`}
      type="number"
      inputMode={step === "1" ? "numeric" : "decimal"}
      step={step}
      min={0}
      className={INPUT_PRECOS}
      aria-invalid={Boolean(erros[`coral.${campo}`])}
      value={coral[campo]}
      onChange={(e) => set(campo, Number(e.target.value))}
    />
  );

  return (
    <div className="grid items-start gap-4 [&>*]:min-w-0 xl:grid-cols-2">
      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Fornecedor do coral</CardTitle>
          <p className="text-xs text-muted">
            Preço na calculadora = (cantores × cachê + produção + técnica, se for nossa) × markup. Um valor por
            apresentação: não muda com a duração.
          </p>
        </CardHeader>
        <CardContent className="grid gap-4 sm:grid-cols-2">
          <label className="flex items-center gap-2 text-sm text-ink sm:col-span-2">
            <input type="checkbox" checked={coral.ativo} onChange={(e) => set("ativo", e.target.checked)} />
            Coral disponível na calculadora
          </label>
          <Campo campo="cache_por_cantor" erro={erro("cache_por_cantor")} rotulo="Cachê por cantor">
            {dinheiro("cache_por_cantor")}
          </Campo>
          <Campo campo="fixo_producao" erro={erro("fixo_producao")} rotulo="Produtor e diretor (valor fixo)">
            {dinheiro("fixo_producao")}
          </Campo>
          <Campo campo="min_cantores" erro={erro("min_cantores")} rotulo="Mínimo de cantores">
            {numero("min_cantores")}
          </Campo>
          <Campo campo="max_cantores" erro={erro("max_cantores")} rotulo="Máximo de cantores">
            {numero("max_cantores")}
          </Campo>
          <Campo campo="markup" erro={erro("markup")} rotulo="Markup do coral" ajuda="Coeficiente sobre o custo todo, técnica inclusa.">
            {numero("markup", "0.1")}
          </Campo>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Técnica do coral</CardTitle>
          <p className="text-xs text-muted">
            Entra no custo só quando a parte técnica é por nossa conta. Microfone e pedestal contam por cantor.
          </p>
        </CardHeader>
        <CardContent className="grid gap-4 sm:grid-cols-2">
          <Campo campo="microfone" erro={erro("microfone")} rotulo="Microfone com fio (por cantor)">
            {dinheiro("microfone")}
          </Campo>
          <Campo campo="pedestal" erro={erro("pedestal")} rotulo="Pedestal de microfone (por cantor)">
            {dinheiro("pedestal")}
          </Campo>
          <Campo campo="retorno" erro={erro("retorno")} rotulo="Retorno frontal (unitário)">
            {dinheiro("retorno")}
          </Campo>
          <Campo campo="retornos_qtd" erro={erro("retornos_qtd")} rotulo="Quantidade de retornos">
            {numero("retornos_qtd")}
          </Campo>
        </CardContent>
      </Card>
    </div>
  );
}
