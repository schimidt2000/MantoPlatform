import { useState } from "react";
import { assetUrl } from "@manto/api-client";
import { AvatarThumb, Button, Combobox, type ComboboxOption } from "@manto/ui";
import { erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useAtualizarPessoa, type Ficha, type PessoaDetalhe } from "../../lib/rh";
import { useTalentDirectory } from "../../lib/talents";
import { ERRO, LABEL } from "../Ponto/campos";

function opcaoDe(ficha: Ficha): ComboboxOption {
  return {
    value: String(ficha.id),
    label: ficha.nome,
    imageUrl: ficha.foto ? assetUrl(ficha.foto) : null,
    imageShape: "circle",
  };
}

/**
 * Liga a pessoa da equipe à própria ficha de artista: é a mesma pessoa com dois propósitos, um
 * interno e um de evento. É essa ligação que permite conferir a escala quando ela bate o ponto no
 * evento. Uma ficha liga a uma pessoa só.
 */
export function FichaDeArtista({ detalhe }: { detalhe: PessoaDetalhe }) {
  const atualizar = useAtualizarPessoa(detalhe.pessoa.id);
  const [busca, setBusca] = useState("");
  const diretorio = useTalentDirectory({ status: "active", q: busca });
  const opcoes: ComboboxOption[] = (diretorio.data?.items ?? []).map((t) =>
    opcaoDe({ id: t.id, nome: t.artistic_name || t.full_name, foto: t.photo_face_path }),
  );
  const ligar = (talentId: number | null) => atualizar.mutate({ talent_id: talentId });
  const erro = erroDoCampo(atualizar.error, "talent_id") ?? mensagemDoErro(atualizar.error);

  if (detalhe.ficha) {
    return (
      <div className="space-y-2">
        <div className="flex items-center gap-3">
          <AvatarThumb
            src={detalhe.ficha.foto ? assetUrl(detalhe.ficha.foto) : null}
            name={detalhe.ficha.nome}
            shape="circle"
          />
          <p className="min-w-0 flex-1 truncate text-sm font-medium text-ink">{detalhe.ficha.nome}</p>
          <Button variant="outline" size="sm" className="h-11" loading={atualizar.isPending}
            onClick={() => ligar(null)}>
            Remover ligação
          </Button>
        </div>
        {erro && <p className={ERRO}>{erro}</p>}
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {detalhe.fichas_sugeridas.length > 0 && (
        <div className="space-y-2">
          <p className="text-sm text-muted">Fichas com o mesmo nome ou e-mail:</p>
          {detalhe.fichas_sugeridas.map((ficha) => (
            <div key={ficha.id} className="flex items-center gap-3">
              <AvatarThumb src={ficha.foto ? assetUrl(ficha.foto) : null} name={ficha.nome} shape="circle" />
              <p className="min-w-0 flex-1 truncate text-sm text-ink">{ficha.nome}</p>
              <Button size="sm" className="h-11" loading={atualizar.isPending} onClick={() => ligar(ficha.id)}>
                Ligar esta ficha
              </Button>
            </div>
          ))}
        </div>
      )}
      <div>
        <label className={LABEL} htmlFor="ficha-busca">Buscar no Banco de Talentos</label>
        <Combobox
          id="ficha-busca"
          options={opcoes}
          value={null}
          onChange={(valor) => valor && ligar(Number(valor))}
          onQueryChange={setBusca}
          loading={diretorio.isFetching}
          placeholder="Digite o nome"
          emptyMessage="Nenhum talento encontrado."
          aria-label="Ficha de artista"
        />
      </div>
      {erro && <p className={ERRO}>{erro}</p>}
    </div>
  );
}
