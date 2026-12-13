import { useEffect, useRef, useState } from "react";
import { Camera, FolderOpen } from "lucide-react";
import { Button, FolhaDeBaixo } from "@manto/ui";
import { plataforma } from "./ambiente";

/** Marca do clique que esta folha mesma dispara, para ele não reabrir a folha. */
const JA_ESCOLHIDO = "mantoJaEscolhido";

/** O campo aceita imagem? Sem `accept`, aceita qualquer arquivo. */
function aceitaImagem(campo: HTMLInputElement): boolean {
  const aceita = campo.accept.trim().toLowerCase();
  if (!aceita) return true;
  return aceita
    .split(",")
    .map((tipo) => tipo.trim())
    .some((tipo) => tipo.startsWith("image/") || /^\.(jpe?g|png|webp|heic|heif|gif)$/.test(tipo));
}

/**
 * "Tirar foto" ou "Escolher arquivo" nos campos de arquivo, só no aplicativo Android (feature 386).
 *
 * No Android, um campo de arquivo sem `capture` abre só o seletor de arquivos, e com `capture` abre
 * direto a câmera, sem escolha. Nenhum campo do sistema tem `capture`. Em vez de mexer em cada
 * tela, este ponto único escuta o toque em qualquer campo de arquivo que aceite imagem e pergunta.
 * No iPhone o seletor do sistema já oferece as duas coisas, e no navegador nada muda.
 */
export function EscolhaDeCamera() {
  const [aberta, setAberta] = useState(false);
  const campo = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    if (plataforma() !== "android") return;
    const aoClicar = (evento: MouseEvent) => {
      const alvo = evento.target;
      if (!(alvo instanceof HTMLInputElement) || alvo.type !== "file") return;
      if (alvo.dataset[JA_ESCOLHIDO]) {
        delete alvo.dataset[JA_ESCOLHIDO];
        return;
      }
      if (alvo.hasAttribute("capture") || alvo.disabled || !aceitaImagem(alvo)) return;
      // Cancela a abertura do seletor: quem abre é a escolha da folha.
      evento.preventDefault();
      campo.current = alvo;
      setAberta(true);
    };
    // Na captura: o clique num campo de arquivo costuma ser disparado por script (`input.click()`),
    // e tem de ser pego antes de o seletor abrir.
    document.addEventListener("click", aoClicar, true);
    return () => document.removeEventListener("click", aoClicar, true);
  }, []);

  const abrir = (comCamera: boolean) => {
    const alvo = campo.current;
    campo.current = null;
    setAberta(false);
    if (!alvo || !alvo.isConnected) return;

    alvo.dataset[JA_ESCOLHIDO] = "1";
    if (!comCamera) {
      alvo.click();
      return;
    }
    // O seletor lê os atributos na hora do clique: valem só para esta abertura.
    const aceitava = alvo.getAttribute("accept");
    alvo.setAttribute("accept", "image/*");
    alvo.setAttribute("capture", "environment");
    alvo.click();
    alvo.removeAttribute("capture");
    if (aceitava === null) alvo.removeAttribute("accept");
    else alvo.setAttribute("accept", aceitava);
  };

  return (
    <FolhaDeBaixo
      aberta={aberta}
      onFechar={() => {
        campo.current = null;
        setAberta(false);
      }}
      titulo="Enviar arquivo"
      className="bg-panel text-ink"
      alcaClassName="bg-line-strong"
    >
      <div className="flex flex-col gap-2 px-6 pb-6 pt-2">
        <Button size="lg" onClick={() => abrir(true)}>
          <Camera className="h-5 w-5" aria-hidden="true" />
          Tirar foto
        </Button>
        <Button size="lg" variant="outline" onClick={() => abrir(false)}>
          <FolderOpen className="h-5 w-5" aria-hidden="true" />
          Escolher arquivo
        </Button>
      </div>
    </FolhaDeBaixo>
  );
}
