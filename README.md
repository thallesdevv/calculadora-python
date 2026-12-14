# Calculadora em Python

[![tests](https://github.com/thallesdevv/calculadora-python/actions/workflows/tests.yml/badge.svg)](https://github.com/thallesdevv/calculadora-python/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-success)

> **English:** a terminal calculator written in Python to practice the fundamentals. It has an interactive menu, accepts comma or dot as the decimal separator, handles invalid input and edge cases, and is covered by unit tests that run on GitHub Actions. Run it with `python calculadora.py` and run the tests with `python -m unittest -v`.

Calculadora de terminal que desenvolvi para praticar lógica de programação em Python. Ela roda num menu interativo, valida o que a pessoa digita e tem testes automatizados.

## Funcionalidades

- Soma, subtração, multiplicação, divisão, potência e resto da divisão
- Aceita vírgula ou ponto como separador decimal (`2,5` ou `2.5`)
- Pede o número de novo quando o valor digitado é inválido
- Mostra o resultado de forma limpa: `15` em vez de `15.0` e `0,3` em vez de `0.30000000000000004`
- Trata divisão por zero, resultados grandes demais e potências sem resultado real
- Menu interativo com opção para sair

## Como executar

Precisa de Python 3.10 ou mais novo. Não há dependências para instalar.

```bash
python calculadora.py
```

## Exemplo de uso

```text
=== CALCULADORA ===
1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão
5 - Potência
6 - Resto da divisão
7 - Sair
Escolha uma opção: 1
Digite o primeiro número: 10
Digite o segundo número: 2,5

Resultado: 12,5
```

## Testes

```bash
python -m unittest -v
```

Os testes também rodam automaticamente no GitHub Actions a cada push e pull request, em Python 3.10 a 3.14, junto com a checagem de tipos pelo `mypy`.

## Estrutura

```text
calculadora.py               operações, menu e leitura dos números
test_calculadora.py          testes automatizados (unittest)
.github/workflows/tests.yml  testes e checagem de tipos no GitHub Actions
```

## O que pratiquei

- Funções, condicionais (`if`) e laços de repetição (`while`)
- Entrada de dados com `input()` e conversão de tipos com `float()`
- Tratamento de erros com `try` / `except`
- Dicionários para montar o menu sem uma cadeia de `if`/`elif`
- Testes automatizados com `unittest` e `unittest.mock`
- Integração contínua com GitHub Actions e anotações de tipo checadas pelo `mypy`

## Dev

Desenvolvido por **Thalles Oliveira**.
