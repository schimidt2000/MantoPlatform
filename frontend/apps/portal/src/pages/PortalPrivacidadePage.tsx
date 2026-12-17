import { useEffect, type ReactNode } from "react";
import { Link, useNavigate } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { EMAIL_DE_CONTATO } from "@manto/nativo";
import { ANOS_DE_GUARDA, DIAS_PARA_CONCLUIR } from "../lib/exclusao";

/**
 * Política de privacidade do Portal do Artista, do Sistema da equipe e do aplicativo de celular
 * (feature 386, FR-043): `/portal/privacidade`, o endereço que vai para a App Store e o Google Play.
 *
 * Fica na SPA do Portal, e não na `/privacidade` do site (feature 354): aquela está cadastrada na
 * Meta e fala da cliente; o site público tem pixel de anúncio e o Portal não (research D14).
 *
 * RASCUNHO até o dono aprovar o texto (tarefa T072). O texto diz o que o sistema faz HOJE; mudou uma
 * regra, confira antes de publicar:
 * - o que sai e o que fica na exclusão: `app/app_celular/exclusao_ops.py` (data-model §5);
 * - a posição só no toque do ponto: `frontend/apps/internal/src/lib/geolocalizacao.ts` e
 *   `PontoMarcacao` (lat, lng, precisão);
 * - avisos pelo FCM (Android e iPhone): `app/push/fcm.py`; o rosto ou a digital: `@manto/nativo`;
 * - as declarações das lojas (`checklists/lojas.md`) têm de bater com esta página.
 */
export function PortalPrivacidadePage() {
  const navigate = useNavigate();

  useEffect(() => {
    const anterior = document.title;
    document.title = "Política de privacidade · Portal e aplicativo da Manto";
    return () => {
      document.title = anterior;
    };
  }, []);

  // Quem chegou por um link de fora (loja, e-mail) não tem para onde voltar dentro do Portal.
  const voltar = () => (window.history.length > 1 ? navigate(-1) : navigate("/"));

  return (
    <div className="min-h-screen bg-bg">
      <div className="mx-auto max-w-lg px-4 pb-[calc(env(safe-area-inset-bottom)+3rem)] pt-[calc(env(safe-area-inset-top)+1rem)]">
        <button
          type="button"
          onClick={voltar}
          className="-ml-2 inline-flex min-h-[44px] items-center gap-1 px-2 text-sm font-medium text-accent"
        >
          <ArrowLeft className="h-4 w-4" aria-hidden="true" />
          Voltar
        </button>
        <p className="mt-4 text-[13px] uppercase tracking-wide text-muted">Manto Produções</p>
        <h1 className="mt-2 text-[28px] font-semibold leading-tight text-accent-dark">
          Política de privacidade
        </h1>
        <p className="mt-4 text-[15px] leading-relaxed text-muted">
          Esta política vale para o Portal do Artista, para o Sistema que a equipe da Manto usa e
          para o aplicativo de celular que abre os dois. Ela diz o que guardamos, para quê, por
          quanto tempo e como pedir a exclusão.
        </p>

        <Bloco titulo="Quem cuida dos seus dados">
          A Manto Produções. Qualquer pedido sobre os seus dados é pelo e-mail <Email />.
        </Bloco>

        <Bloco titulo="Para quem é">
          Para artistas cadastrados pela Manto e para a equipe da empresa, maiores de 18 anos. Não há
          cadastro aberto ao público dentro do aplicativo.
        </Bloco>

        <Bloco titulo="O que guardamos do artista e para quê">
          <ul className="list-disc space-y-2 pl-5">
            <li>
              <strong className="text-ink">O cadastro</strong>: nome, nome artístico, CPF, RG,
              telefone, e-mail, data de nascimento, gênero, raça, idiomas, habilidades, medidas e
              tamanhos, fotos e documentos. Servem para escalar você nos personagens e eventos e
              preparar o figurino.
            </li>
            <li>
              <strong className="text-ink">Carro e CNH</strong>, para quem dirige até os eventos.
            </li>
            <li>
              <strong className="text-ink">Chave Pix, cachês e pagamentos</strong>, para pagar o
              seu trabalho.
            </li>
            <li>
              <strong className="text-ink">A agenda</strong>: convites, eventos em que você está
              escalado e as avaliações que você envia depois de cada evento.
            </li>
          </ul>
        </Bloco>

        <Bloco titulo="O que guardamos da equipe e para quê">
          Nome, e-mail, papel no sistema, as conversas com clientes que a pessoa atende, comissões e
          salário de quem recebe pela Manto, e o registro de ponto de quem bate ponto.
        </Bloco>

        <Bloco titulo="O que o aplicativo usa do celular">
          Cada permissão é pedida só na hora em que a função é usada, e o aplicativo continua
          funcionando se você disser não.
          <ul className="mt-2 list-disc space-y-2 pl-5">
            <li>
              <strong className="text-ink">Localização</strong>: só no momento em que alguém da
              equipe toca para bater o ponto ou para marcar o local da sede, para registrar onde
              isso foi feito. Nunca em segundo plano. O artista não bate ponto.
            </li>
            <li>
              <strong className="text-ink">Câmera e arquivos</strong>: só quando você escolhe tirar
              uma foto, gravar um vídeo ou enviar um arquivo (foto, vídeo, documento, comprovante).
              O aplicativo não lê a sua galeria; só grava nela uma imagem quando você pede para
              salvar.
            </li>
            <li>
              <strong className="text-ink">Microfone</strong>: só quando alguém da equipe grava um
              áudio para responder uma cliente, e no som de um vídeo que você grava para enviar.
            </li>
            <li>
              <strong className="text-ink">Avisos</strong>: um identificador deste celular, para
              mandar convites e mudanças de agenda ao artista e mensagens de clientes e lembretes de
              ponto à equipe. Você desliga em Minha conta ou nos ajustes do celular.
            </li>
            <li>
              <strong className="text-ink">Rosto ou digital</strong>: a conferência acontece no
              próprio celular. A Manto não recebe a imagem do seu rosto nem a sua digital.
            </li>
            <li>
              <strong className="text-ink">Dados do aparelho</strong>: modelo, sistema e versão do
              aplicativo, para manter você conectado com segurança.
            </li>
          </ul>
          <p className="mt-2">
            O Portal e o aplicativo não têm rastreamento para anúncio e não seguem você em outros
            aplicativos ou sites.
          </p>
        </Bloco>

        <Bloco titulo="Quem vê">
          A equipe da Manto, com login e senha, e cada pessoa só o que o trabalho dela precisa. O
          artista vê só os próprios dados, a própria agenda e o figurino dos eventos em que está.
        </Bloco>

        <Bloco titulo="Com quem dividimos">
          <ul className="list-disc space-y-2 pl-5">
            <li>
              <strong className="text-ink">Render</strong>, a empresa que hospeda o nosso sistema,
              com servidores nos Estados Unidos.
            </li>
            <li>
              <strong className="text-ink">Google</strong>: a agenda dos eventos e a entrega dos
              avisos no celular (Firebase).
            </li>
            <li>
              <strong className="text-ink">Apple</strong>: a entrega dos avisos no iPhone.
            </li>
            <li>
              <strong className="text-ink">O banco</strong> pelo qual pagamos o cachê.
            </li>
          </ul>
          <p className="mt-2">Não vendemos nem emprestamos os seus dados.</p>
        </Bloco>

        <Bloco titulo="Por quanto tempo">
          Guardamos o cadastro enquanto a conta existe. Quando a conta é excluída, apagamos os dados
          em até {DIAS_PARA_CONCLUIR} dias. Os registros de pagamento (nome, CPF, chave Pix e os
          cachês) ficam por {ANOS_DE_GUARDA} anos, porque a lei manda guardar. Da equipe, o registro
          de ponto e da relação de trabalho fica pelo prazo da lei trabalhista.
        </Bloco>

        <Bloco titulo="Excluir a conta">
          No Portal, abra Minha conta e toque em Excluir minha conta: o acesso acaba na hora. Quem é
          da equipe pede pelo Sistema, em Minha conta. Sem acesso? Faça o pedido na{" "}
          <Link to="/excluir-conta" className="text-accent underline underline-offset-2">
            página de exclusão de conta
          </Link>
          .
        </Bloco>

        <Bloco titulo="Seus direitos">
          Você pode pedir para ver, corrigir ou apagar os seus dados e saber com quem foram
          divididos, pelo e-mail <Email />. O que a lei nos obriga a guardar fica só pelo prazo
          dela.
        </Bloco>

        <p className="mt-8 text-[12px] text-muted">Atualizado em 17 de dezembro de 2026.</p>
      </div>
    </div>
  );
}

function Bloco({ titulo, children }: { titulo: string; children: ReactNode }) {
  return (
    <section className="mt-8">
      <h2 className="text-[17px] font-semibold text-ink">{titulo}</h2>
      <div className="mt-2 text-[15px] leading-relaxed text-muted">{children}</div>
    </section>
  );
}

function Email() {
  return (
    <a
      href={`mailto:${EMAIL_DE_CONTATO}`}
      className="break-words text-accent underline underline-offset-2"
    >
      {EMAIL_DE_CONTATO}
    </a>
  );
}
