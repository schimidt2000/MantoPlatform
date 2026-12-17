import { ANOS_DE_GUARDA, DIAS_PARA_CONCLUIR } from "../lib/exclusao";

/**
 * O que a exclusão da conta apaga e o que a lei manda guardar (feature 386, FR-039). A mesma lista
 * aparece no "Excluir minha conta" e na página pública de pedido; a fonte da regra é a seção 5 do
 * `data-model.md` da feature.
 */
export function OQueSaiEOQueFica() {
  return (
    <div className="space-y-4 text-sm">
      <section className="space-y-1.5">
        <h2 className="font-semibold text-ink">O que é apagado</h2>
        <ul className="list-disc space-y-1 pl-5 text-muted">
          <li>Fotos e documentos</li>
          <li>Telefone e e-mail</li>
          <li>Data de nascimento, medidas e tamanhos</li>
          <li>Dados do carro e da CNH</li>
          <li>Senha e acesso ao Portal e ao aplicativo</li>
        </ul>
      </section>
      <section className="space-y-1.5">
        <h2 className="font-semibold text-ink">O que fica guardado</h2>
        <p className="text-muted">
          Por {ANOS_DE_GUARDA} anos, porque a lei manda guardar os registros de pagamento: nome,
          CPF, chave Pix e os cachês com a situação de cada pagamento. Cachê que a Manto ainda deve
          a você continua sendo pago.
        </p>
      </section>
      <section className="space-y-1.5">
        <h2 className="font-semibold text-ink">Prazo</h2>
        <p className="text-muted">
          A Manto conclui a exclusão em até {DIAS_PARA_CONCLUIR} dias depois do pedido.
        </p>
      </section>
    </div>
  );
}
