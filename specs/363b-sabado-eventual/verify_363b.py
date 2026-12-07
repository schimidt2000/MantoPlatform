"""verify_363b — dia da jornada que não é de toda semana (o sábado da Lucimara e do Ruan).

Roda contra o espelho da 363 (``.local-db-url``), pela API, com conferência por conexão separada.
Reaproveita a semente, a limpeza e os dublês do ``verify_363.py`` (relógio do RH e mapa trocados; os
usuários são os ``__v363_*``), por isso os dois não rodam ao mesmo tempo.

    cd C:\\tmp\\mp363
    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs/363b-sabado-eventual/verify_363b.py

O roteiro anda no tempo: cadastro em 01/12/2026, jornadas valendo de 07/12 em diante, e um sábado por
cenário até 09/01/2027.
"""

from __future__ import annotations

import json
import sys
from datetime import date, datetime, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "363-ponto-digital"))

import verify_363 as v  # noqa: E402

from app.rh import constantes as K  # noqa: E402
from app.rh import ponto_calculo  # noqa: E402
from app.rh.ponto_calculo import Batida, Contexto, Previsto  # noqa: E402

CADASTRO = date(2026, 12, 1)
INICIO = date(2026, 12, 7)  # segunda
SEX1, SAB1, SEG2 = date(2026, 12, 11), date(2026, 12, 12), date(2026, 12, 14)
SAB2, SAB3 = date(2026, 12, 19), date(2026, 12, 26)
SAB4 = date(2027, 1, 2)
SAB5, SEG6 = date(2027, 1, 9), date(2027, 1, 11)

DIA_FIXO_MIN = 420  # 8 horas menos 1 de intervalo
SEG_A_SEX_9_17 = [
    {"dia": n, "entrada": "09:00", "saida": "17:00", "intervalo_min": 60} for n in range(5)
]
SABADO_EVENTUAL = {
    "dia": 5,
    "entrada": "08:00",
    "saida": "16:00",
    "intervalo_min": 60,
    "eventual": True,
}
SEG_A_SEX_8_16 = [
    {"dia": n, "entrada": "08:00", "saida": "16:00", "intervalo_min": 60} for n in range(5)
]
RESUMO_DA_LUCI = "seg a sex, 9h às 17h; sáb em algumas semanas, 8h às 16h"


def _salvar_jornada(chave: str, pessoa: str, dias: list[dict], *, esperado: int | None = None):
    return v.api(
        chave,
        "POST",
        f"/api/rh/pessoas/{v.estado[pessoa]}/jornadas",
        esperado=esperado,
        json={"inicio_em": INICIO.isoformat(), "dias": dias},
    )


def _dias_no_banco(pessoa: str) -> list[dict]:
    linha = v._um(
        "SELECT dias_json FROM rh_jornadas WHERE user_id = :u AND fim_em IS NULL",
        u=v.estado[pessoa],
    )
    return json.loads(linha[0]) if linha else []


def _da_equipe(pessoa: str) -> dict:
    pessoas = v.api("rh", "GET", "/api/rh/equipe", esperado=200).get_json()["pessoas"]
    return next(p for p in pessoas if p["id"] == v.estado[pessoa])


def _meu(chave: str) -> dict:
    return v.api(chave, "GET", "/api/ponto/meu", esperado=200).get_json()


def _dia_da_semana(meu: dict, dia: date) -> dict:
    return next(d for d in meu["semana"]["dias"] if d["dia"] == dia.isoformat())


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def cen_01_salvar_com_sabado_eventual() -> None:
    v.agora_e(CADASTRO, "09:00")
    v.api(
        "rh",
        "PUT",
        "/api/rh/sede",
        esperado=200,
        json={"lat": v.SEDE[0], "lng": v.SEDE[1], "raio_sede_m": 300, "raio_evento_m": 500},
    )
    r = _salvar_jornada("rh", "luci", [*SEG_A_SEX_9_17, SABADO_EVENTUAL], esperado=201)
    jornada = r.get_json()["jornada"]
    sabado = next(d for d in jornada["dias"] if d["dia"] == 5)
    v._garante(sabado.get("eventual") is True, f"o sábado devia voltar eventual: {sabado}")
    v._garante(
        all(not d.get("eventual") for d in jornada["dias"] if d["dia"] != 5),
        f"só o sábado é eventual: {jornada['dias']}",
    )
    v._garante(
        jornada["carga_semanal_min"] == 5 * DIA_FIXO_MIN,
        f"a carga semanal soma só os dias fixos: {jornada['carga_semanal_min']}",
    )
    v._garante(jornada["resumo"] == RESUMO_DA_LUCI, f"resumo: {jornada['resumo']!r}")
    gravados = _dias_no_banco("luci")
    v._garante(
        [d.get("eventual") for d in gravados] == [None] * 5 + [True],
        f"o banco devia marcar só o sábado: {gravados}",
    )
    _salvar_jornada("rh", "colega", SEG_A_SEX_8_16, esperado=201)
    v._garante(
        all("eventual" not in d for d in _dias_no_banco("colega")),
        "jornada sem dia eventual não devia ganhar a chave",
    )


def cen_02_eventual_invalido() -> None:
    antes = _dias_no_banco("luci")
    torto = {**SABADO_EVENTUAL, "eventual": "sim"}
    r = _salvar_jornada("rh", "luci", [*SEG_A_SEX_9_17, torto])
    corpo = r.get_json() or {}
    v._garante(r.status_code == 400, f"devia recusar com 400, veio {r.status_code}")
    v._garante("dias" in json.dumps(corpo), f"o erro devia apontar o campo dias: {corpo}")
    v._garante(_dias_no_banco("luci") == antes, "a jornada mudou apesar da recusa")


def cen_03_comum_nao_salva() -> None:
    antes = _dias_no_banco("luci")
    r = _salvar_jornada("luci", "luci", SEG_A_SEX_8_16)
    v._garante(r.status_code == 403, f"usuário comum devia levar 403, veio {r.status_code}")
    v._garante(_dias_no_banco("luci") == antes, "a jornada mudou sem permissão")


def cen_04_jornada_que_comeca_depois() -> None:
    luci = _da_equipe("luci")
    v._garante(luci["jornada"] is not None, "a jornada que começa em 07/12 não apareceu na equipe")
    v._garante(luci["jornada"]["resumo"] == RESUMO_DA_LUCI, f"resumo: {luci['jornada']}")
    v._garante(
        luci["jornada"].get("comeca_em") == INICIO.isoformat(),
        f"devia dizer quando começa: {luci['jornada']}",
    )
    v._garante(luci["hoje"] is None, f"antes do início não há 'hoje': {luci['hoje']}")
    eu = v.api("luci", "GET", "/api/auth/me", esperado=200).get_json()
    v._garante(eu.get("bate_ponto") is False, "antes do início a pessoa ainda não bate o ponto")
    v.agora_e(INICIO, "09:00")
    luci = _da_equipe("luci")
    v._garante(
        luci["jornada"].get("comeca_em") is None and luci["hoje"] == K.HOJE_FALTA_ENTRADA,
        f"no dia do início a jornada já vale: {luci['jornada']} / {luci['hoje']}",
    )


def cen_05_sabado_fora_da_jornada() -> None:
    v.agora_e(SAB1, "08:00")
    r = v.bater("colega", "entrada")
    v._garante(
        r.status_code == 409 and v.codigo(r) == K.RECUSA_SEM_JORNADA_NO_DIA,
        f"sábado fora da jornada devia ser recusado: {r.status_code} {v.codigo(r)}",
    )
    v._garante(not v._marcacoes("colega", SAB1), "a batida recusada foi gravada")
    v._garante(
        _meu("colega")["hoje"]["situacao"] == K.HOJE_SEM_JORNADA,
        "para quem não tem sábado, hoje não é dia de jornada",
    )


def cen_06_sem_batida_e_folga() -> None:
    v.agora_e(SEG2, "09:00")
    sabado = v.dia_no_rh("luci", SAB1)
    v._garante(
        sabado["situacao"] == K.DIA_FOLGA
        and sabado["previsto_min"] == 0
        and sabado["pendencias"] == [],
        f"sábado eventual sem batida devia ser folga: {sabado}",
    )
    sexta = v.dia_no_rh("luci", SEX1)
    v._garante(
        sexta["situacao"] == K.DIA_FALTA and K.PENDENCIA_DIA_SEM_BATIDA in sexta["pendencias"],
        f"a sexta sem batida devia seguir falta: {sexta}",
    )
    itens = v.pendencias()
    v._garante(
        len(v._da_luci(itens, K.PENDENCIA_DIA_SEM_BATIDA, SEX1)) == 1,
        "a sexta devia estar nas pendências do RH",
    )
    do_sabado = [
        i for i in itens if i["pessoa"]["id"] == v.estado["luci"] and i["dia"] == SAB1.isoformat()
    ]
    v._garante(not do_sabado, f"o sábado de folga virou pendência: {do_sabado}")


def cen_07_bater_no_sabado() -> None:
    v.agora_e(SAB2, "08:00")
    v.bater("luci", "entrada", esperado=201)
    v.agora_e(SAB2, "16:00")
    v.bater("luci", "saida", esperado=201)
    v._garante(len(v._marcacoes("luci", SAB2)) == 2, "as duas batidas do sábado não foram gravadas")
    dia = v.dia_no_rh("luci", SAB2)
    v._garante(
        dia["situacao"] == K.DIA_FECHADO
        and dia["previsto_min"] == DIA_FIXO_MIN
        and dia["feito_min"] == DIA_FIXO_MIN
        and dia["saldo_min"] == 0,
        f"sábado trabalhado devia fechar em dia: {dia}",
    )


def cen_08_sair_antes_no_sabado() -> None:
    v.agora_e(SAB3, "08:00")
    v.bater("luci", "entrada", esperado=201)
    v.agora_e(SAB3, "15:30")
    # 30 minutos antes passam do limite da 376: a saída leva o motivo; a conta não muda.
    v.bater("luci", "saida", esperado=201, justificativa="verify 363b: saída 30 min antes")
    dia = _dia_da_semana(_meu("luci"), SAB3)
    v._garante(
        dia["previsto_min"] == DIA_FIXO_MIN and dia["saldo_min"] == -30,
        f"sair 30 min antes devia virar débito de 30 min: {dia}",
    )


def cen_09_hoje_e_sabado_eventual() -> None:
    v.agora_e(SAB4, "08:30")
    meu = _meu("luci")
    hoje = meu["hoje"]
    v._garante(
        hoje["situacao"] == K.HOJE_FALTA_ENTRADA and hoje["proximas"] == ["entrada"],
        f"a pessoa devia poder bater a entrada: {hoje['situacao']} {hoje['proximas']}",
    )
    v._garante(
        (hoje.get("previsto") or {}).get("eventual") is True,
        f"a tela precisa saber que o dia é eventual: {hoje.get('previsto')}",
    )
    dia = _dia_da_semana(meu, SAB4)
    v._garante(
        dia["situacao"] == K.DIA_FOLGA and dia["previsto_min"] == 0,
        f"sem batida, o sábado de hoje não cobra horas: {dia}",
    )
    v._garante(
        meu["semana"]["previsto_min"] == 5 * DIA_FIXO_MIN,
        f"a semana devia prever só os dias fixos: {meu['semana']['previsto_min']}",
    )
    v._garante(
        _da_equipe("luci")["hoje"] == K.HOJE_SEM_JORNADA,
        "para o RH, sábado eventual sem batida não é 'ainda não bateu a entrada'",
    )


def cen_10_entrada_sem_saida() -> None:
    v.agora_e(SAB5, "08:00")
    v.bater("luci", "entrada", esperado=201)
    v.agora_e(SEG6, "09:00")
    dia = v.dia_no_rh("luci", SAB5)
    v._garante(
        dia["situacao"] == K.DIA_INCOMPLETO and dia["pendencias"] == ["falta_saida"],
        f"entrada sem saída devia ficar pendente: {dia}",
    )
    v._garante(
        len(v._da_luci(v.pendencias(), K.PENDENCIA_DIA_INCOMPLETO, SAB5)) == 1,
        "o sábado incompleto devia estar nas pendências do RH",
    )


def cen_11_calculo_puro() -> None:
    eventual = Previsto(time(8), time(16), 60, eventual=True)
    fixo = Previsto(time(8), time(16), 60)
    for rotulo, hoje in (("passado", SEG2), ("hoje", SAB1), ("futuro", SEX1)):
        r = ponto_calculo.calcular_dia(Contexto(dia=SAB1, hoje=hoje, previsto=eventual))
        v._garante(
            r.situacao == K.DIA_FOLGA
            and r.previsto_min == 0
            and not r.e_falta
            and not r.falta_pendente,
            f"dia eventual sem batida ({rotulo}) devia ser folga: {r}",
        )
    controle = ponto_calculo.calcular_dia(Contexto(dia=SAB1, hoje=SEG2, previsto=fixo))
    v._garante(
        controle.situacao == K.DIA_FALTA and controle.falta_pendente, f"controle: {controle}"
    )
    entrada = Batida(K.TIPO_ENTRADA, datetime.combine(SAB1, time(8, 0)))
    saida = Batida(K.TIPO_SAIDA, datetime.combine(SAB1, time(16, 0)))
    fechado = ponto_calculo.calcular_dia(
        Contexto(dia=SAB1, hoje=SEG2, previsto=eventual, batidas=[entrada, saida])
    )
    v._garante(
        fechado.situacao == K.DIA_FECHADO
        and fechado.previsto_min == DIA_FIXO_MIN
        and fechado.saldo_min == 0,
        f"dia eventual trabalhado: {fechado}",
    )
    aberto = Contexto(dia=SAB1, hoje=SAB1, previsto=eventual, batidas=[entrada])
    r = ponto_calculo.calcular_dia(aberto)
    v._garante(
        r.situacao == K.DIA_HOJE and r.previsto_min == DIA_FIXO_MIN,
        f"com a entrada batida o dia eventual passa a cobrar o previsto: {r}",
    )
    referencia = ponto_calculo.saida_de_referencia(aberto, datetime.combine(SAB1, time(10, 0)))
    v._garante(
        referencia == datetime.combine(SAB1, time(16, 0)),
        f"a projeção do dia aberto usa a saída do sábado: {referencia}",
    )
    em_ferias = ponto_calculo.calcular_dia(
        Contexto(dia=SAB1, hoje=SEG2, previsto=eventual, em_ferias=True)
    )
    v._garante(em_ferias.situacao == K.DIA_FERIAS, f"a cobertura vem antes da folga: {em_ferias}")


def main() -> int:
    print("363b — dia da jornada que não é de toda semana")
    passos = [
        ("1. salvar a jornada com o sábado eventual", cen_01_salvar_com_sabado_eventual),
        ("2. eventual que não é verdadeiro ou falso (DEVE falhar)", cen_02_eventual_invalido),
        ("3. usuário comum salvando jornada (DEVE falhar)", cen_03_comum_nao_salva),
        ("4. jornada que começa depois aparece na equipe", cen_04_jornada_que_comeca_depois),
        ("5. sábado fora da jornada (DEVE falhar)", cen_05_sabado_fora_da_jornada),
        ("6. sábado eventual sem batida é folga", cen_06_sem_batida_e_folga),
        ("7. bater no sábado eventual", cen_07_bater_no_sabado),
        ("8. sair antes no sábado eventual", cen_08_sair_antes_no_sabado),
        ("9. hoje é sábado eventual", cen_09_hoje_e_sabado_eventual),
        ("10. entrada sem saída no sábado eventual", cen_10_entrada_sem_saida),
        ("11. o cálculo puro", cen_11_calculo_puro),
    ]
    try:
        v.preparar()
        for nome, fn in passos:
            v.cenario(nome, fn)
    finally:
        if v.MANTER:
            print("  --manter: semente deixada no banco (a próxima rodada limpa antes de começar)")
        else:
            v.cenario("12. limpeza", v.cen_31_limpeza)
    ok = sum(1 for _, passou, _ in v.resultados if passou)
    print(f"\n{ok}/{len(v.resultados)} OK")
    for nome, passou, erro in v.resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(v.resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
