"""Apoio local ao diagnóstico do apêndice F. Nenhum registro é persistido."""

import sys
from collections.abc import Callable, Sequence

ROTAS = (
    "1 | map-gtm | 01",
    "2 | model-gtm-data | 02/03",
    "3 | demanda | 04/05",
    "4 | review-pipeline | 06/07",
    "5 | manage-expansion | 08",
)


def _diagnosticar(respostas: Sequence[str]) -> str:
    opcoes = [item.upper() for item in respostas]
    if len(opcoes) > len(ROTAS) or set(opcoes) - {"S", "N", "?"}:
        raise ValueError(f"{respostas!r} inválido. Use até cinco respostas S, N ou ?.")
    for indice, rota in enumerate(ROTAS):
        if indice >= len(opcoes) or opcoes[indice] == "?":
            return f"Perguntar {indice + 1}"
        if opcoes[indice] == "N":
            return rota
    return "govern-gtm > improve-gtm"


def executar(
    argumentos: Sequence[str], calculadora: Callable[[str, Sequence[str]], str]
) -> str:
    """Interpreta a consulta local. Exemplo: executar(["diagnostico", "S"], calcular)."""
    if argumentos and argumentos[0] == "diagnostico":
        return _diagnosticar(argumentos[1:])
    if argumentos and argumentos[0] in {"taxa", "nrr"}:
        return calculadora(argumentos[0], argumentos[1:])
    raise ValueError(f"{argumentos!r} inválido. Use diagnostico, taxa ou nrr.")


if __name__ == "__main__":
    from indicadores import calcular

    try:
        print(executar(sys.argv[1:], calcular))
    except ValueError as erro:
        sys.exit(str(erro))
