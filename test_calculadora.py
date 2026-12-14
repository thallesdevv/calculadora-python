import unittest
from unittest.mock import patch

import calculadora


class TestOperacoes(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(calculadora.soma(2, 3), 5)
        self.assertAlmostEqual(calculadora.soma(0.1, 0.2), 0.3)

    def test_subtracao(self):
        self.assertEqual(calculadora.subtracao(10, 4), 6)
        self.assertEqual(calculadora.subtracao(4, 10), -6)

    def test_multiplicacao(self):
        self.assertEqual(calculadora.multiplicacao(3, 4), 12)
        self.assertEqual(calculadora.multiplicacao(-2, 2.5), -5)

    def test_divisao(self):
        self.assertEqual(calculadora.divisao(10, 4), 2.5)

    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculadora.divisao(1, 0)


class TestPotencia(unittest.TestCase):
    def test_potencia(self):
        self.assertEqual(calculadora.potencia(2.0, 10.0), 1024)
        self.assertEqual(calculadora.potencia(9.0, 0.5), 3)
        self.assertEqual(calculadora.potencia(2.0, -1.0), 0.5)

    def test_zero_com_expoente_negativo(self):
        with self.assertRaises(ZeroDivisionError):
            calculadora.potencia(0.0, -1.0)

    def test_sem_resultado_real(self):
        with self.assertRaises(ValueError):
            calculadora.potencia(-8.0, 0.5)

    def test_resultado_grande_demais(self):
        with self.assertRaises(OverflowError):
            calculadora.potencia(10.0, 400.0)


class TestResto(unittest.TestCase):
    def test_resto(self):
        self.assertEqual(calculadora.resto(10.0, 3.0), 1)
        self.assertEqual(calculadora.resto(5.5, 2.0), 1.5)

    def test_resto_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculadora.resto(1.0, 0.0)


class TestLerNumero(unittest.TestCase):
    @patch("builtins.input", return_value="2,5")
    def test_aceita_virgula(self, _):
        self.assertEqual(calculadora.ler_numero("> "), 2.5)

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["abc", "", "7"])
    def test_repete_ate_valor_valido(self, mock_input, mock_print):
        self.assertEqual(calculadora.ler_numero("> "), 7)
        self.assertEqual(mock_input.call_count, 3)
        self.assertEqual(mock_print.call_count, 2)

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["nan", "inf", "1e999", "3"])
    def test_recusa_nan_e_infinito(self, _, mock_print):
        self.assertEqual(calculadora.ler_numero("> "), 3)
        self.assertEqual(mock_print.call_count, 3)


class TestFormatarNumero(unittest.TestCase):
    def test_inteiro_sem_casa_decimal(self):
        self.assertEqual(calculadora.formatar_numero(15.0), "15")

    def test_virgula_decimal(self):
        self.assertEqual(calculadora.formatar_numero(2.5), "2,5")

    def test_remove_ruido_de_ponto_flutuante(self):
        self.assertEqual(calculadora.formatar_numero(0.1 + 0.2), "0,3")

    def test_zero_negativo(self):
        self.assertEqual(calculadora.formatar_numero(-0.0), "0")

    def test_numero_grande(self):
        self.assertEqual(calculadora.formatar_numero(1e20), "1e+20")


class TestMain(unittest.TestCase):
    @staticmethod
    def mensagens(mock_print):
        return [str(c.args[0]) for c in mock_print.call_args_list if c.args]

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["1", "10", "5", "7"])
    def test_soma_e_sair(self, _, mock_print):
        calculadora.main()
        mock_print.assert_any_call("\nResultado:", "15")
        mock_print.assert_any_call("Programa encerrado!")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["5", "2", "8", "6", "10", "4", "7"])
    def test_potencia_e_resto(self, _, mock_print):
        calculadora.main()
        mock_print.assert_any_call("\nResultado:", "256")
        mock_print.assert_any_call("\nResultado:", "2")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["4", "1", "0", "9", "7"])
    def test_divisao_por_zero_e_opcao_invalida(self, _, mock_print):
        calculadora.main()
        self.assertIn("Não é possível dividir por zero.", self.mensagens(mock_print))
        self.assertIn("Opção inválida!", self.mensagens(mock_print))

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["3", "1e308", "10", "7"])
    def test_resultado_grande_demais(self, _, mock_print):
        calculadora.main()
        self.assertIn("Resultado grande demais para calcular.", self.mensagens(mock_print))


if __name__ == "__main__":
    unittest.main()
