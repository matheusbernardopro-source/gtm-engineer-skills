"""Cálculos para as fichas de conversão e retenção da carteira inicial."""

import re
from collections.abc import Sequence
from decimal import Decimal, localcontext

AUSENTE = "Indisponível (dado ausente)"


def _ler_valor(campo: str) -> Decimal | None:
    if campo == "?":
        return None
    if not re.fullmatch(r"[0-9]+(?:[.,][0-9]+)?", campo):
        raise ValueError(f"{campo!r} inválido. Esperado número não negativo ou ?.")
    return Decimal(campo.replace(",", "."))


def _percentual(parte: Decimal, base: Decimal) -> str:
    if not base:
        return "Indisponível (base zero)"
    return f"{parte * 100 / base:.2f}%".replace(".", ",")


def _conversao(avancos: Decimal | None, elegiveis: Decimal | None) -> str:
    for valor in (avancos, elegiveis):
        if valor is not None and valor != valor.to_integral_value():
            raise ValueError(
                f"{valor} inválido. Esperado um número inteiro de registros."
            )
    if avancos is None or elegiveis is None:
        return AUSENTE
    if avancos > elegiveis:
        raise ValueError(f"{avancos}/{elegiveis} inválido. Esperado avanços ≤ base.")
    return _percentual(avancos, elegiveis)


def _retencao(
    inicio: Decimal | None,
    expansao: Decimal | None,
    reducao: Decimal | None,
    perda: Decimal | None,
) -> str:
    if inicio is None:
        return AUSENTE
    # Uma dedução conhecida já pode superar a carteira mesmo com a outra em aberto.
    deducoes = sum(valor for valor in (reducao, perda) if valor is not None)
    if deducoes > inicio:
        raise ValueError(f"{deducoes} inválido. Esperado perdas e reduções ≤ {inicio}.")
    if expansao is None or reducao is None or perda is None:
        return AUSENTE
    return _percentual(inicio + expansao - deducoes, inicio)


def _valores(campos: Sequence[str], quantidade: int) -> list[Decimal | None]:
    if len(campos) != quantidade:
        raise ValueError(
            f"{campos!r} inválido. Esperado um conjunto de {quantidade} valores."
        )
    return [_ler_valor(campo) for campo in campos]


def calcular(metrica: str, campos: Sequence[str]) -> str:
    """Calcula sem preencher lacunas. Exemplo: calcular("taxa", ["3", "20"])."""
    with localcontext() as contexto:
        contexto.prec = sum(map(len, campos)) + 10
        if metrica == "taxa":
            return _conversao(*_valores(campos, 2))
        if metrica == "nrr":
            return _retencao(*_valores(campos, 4))
    raise ValueError(f"{metrica!r} inválida. Esperado taxa ou nrr.")
