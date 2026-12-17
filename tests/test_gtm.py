"""Synthetic examples exercise the same interface the skills invoke."""

import sys
import unittest
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "plugins/gtm-engineer-skills/skills/ask-gtm/scripts"))

try:
    from gtm import executar as consultar
    from indicadores import calcular
finally:
    sys.path.pop(0)

executar = partial(consultar, calculadora=calcular)


class Diagnostico(unittest.TestCase):
    def test_primeira_negativa_define_a_rota(self) -> None:
        esperadas = (
            "1 | map-gtm | 01",
            "2 | model-gtm-data | 02/03",
            "3 | demanda | 04/05",
            "4 | review-pipeline | 06/07",
            "5 | manage-expansion | 08",
            "govern-gtm > improve-gtm",
        )
        for posicao, esperado in enumerate(esperadas):
            respostas = ["S"] * posicao + ["N"] * (5 - posicao)
            self.assertEqual(executar(["diagnostico", *respostas]), esperado)

    def test_lacuna_anterior_impede_conclusao(self) -> None:
        self.assertEqual(executar(["diagnostico"]), "Perguntar 1")
        self.assertEqual(executar(["diagnostico", "S"]), "Perguntar 2")
        self.assertEqual(executar(["diagnostico", "s", "?", "n"]), "Perguntar 2")
        self.assertEqual(executar(["diagnostico", "n", "?"]), "1 | map-gtm | 01")

    def test_rejeita_respostas_invalidas(self) -> None:
        for respostas in [["talvez"], ["S"] * 6, ["N", "X"]]:
            with self.assertRaisesRegex(ValueError, "S, N"):
                executar(["diagnostico", *respostas])

    def test_comando_desconhecido_sugere_uso(self) -> None:
        for argumentos in [[], ["ignorar"]]:
            with self.assertRaisesRegex(ValueError, "diagnostico"):
                executar(argumentos)


class Indicadores(unittest.TestCase):
    def test_metrica_desconhecida_informa_apenas_as_opcoes_validas(self) -> None:
        mensagem = r"^'diagnostico'.*taxa ou nrr\.$"
        with self.assertRaisesRegex(ValueError, mensagem):
            calcular("diagnostico", ["S"])

    def test_lacunas_nao_ocultam_erros_observaveis(self) -> None:
        for consulta in [
            "taxa 1.5 ?",
            "taxa ? 0.1",
            "nrr 10 ? 11 0",
            "nrr 5 0 ? 6",
            "nrr 10 ? 5 6",
        ]:
            with self.assertRaisesRegex(ValueError, "Esperado"):
                executar(consulta.split())

    def test_conversao_preserva_unidade(self) -> None:
        self.assertEqual(executar(["taxa", "1", "3"]), "33,33%")
        self.assertEqual(executar(["taxa", "0", "4"]), "0,00%")
        self.assertEqual(executar(["taxa", "4", "4"]), "100,00%")

    def test_nrr_usa_somente_a_base_inicial(self) -> None:
        self.assertEqual(executar(["nrr", "100", "25", "5", "10"]), "110,00%")
        self.assertEqual(executar(["nrr", "200,50", "0", "0", "200.50"]), "0,00%")
        with self.assertRaisesRegex(ValueError, "4"):
            executar(["nrr", "100", "25", "5", "10", "40"])

    def test_ausencia_e_base_zero_nao_viram_taxa(self) -> None:
        for consulta in [
            "taxa ? 30",
            "taxa 0 0",
            "nrr 100 5 ? 0",
            "nrr 0 0 0 0",
            "nrr ? 1 1 1",
        ]:
            self.assertTrue(executar(consulta.split()).startswith("Indisponível"))
        with self.assertRaisesRegex(ValueError, "2"):
            executar(["taxa", "3"])

    def test_inconsistencias_explicitas(self) -> None:
        for consulta in [
            "taxa 11 10",
            "taxa -1 20",
            "taxa 2.5 5",
            "taxa 1 NaN",
            "taxa 1 inf",
            "nrr 10 30 9 2",
            "nrr 2 -1 0 0",
            "taxa 1 lixo",
            "nrr 1 1e200 0 0",
            "taxa ? -3",
        ]:
            with self.assertRaisesRegex(ValueError, "Esperado"):
                executar(consulta.split())
