# Literais Numéricos — Autômatos na prática

Trabalho prático de **Linguagens Formais e Autômatos** (Ciência da Computação · 2026.2 · Prof. Dr. Leonardo Angelo).

**Tema 3 · Literais numéricos · ★★☆ · AFD**

Todo compilador começa reconhecendo números. Este projeto implementa um **AFD** que reconhece literais numéricos de uma linguagem, símbolo por símbolo, sem usar biblioteca de expressões regulares nem funções prontas de conversão (`float()`, `int()`, `parseFloat`...).

## Integrantes

| Nome | Matrícula |
|------|-----------|
| _a preencher_ | |
| _a preencher_ | |
| _a preencher_ | |

## A linguagem

**Alfabeto Σ:** dígitos `0`–`9`, sinais `+` e `-`, ponto `.` e as letras `e` e `E`.

Uma palavra é aceita quando segue, nesta ordem:

1. **Sinal opcional** (`+` ou `-`) no começo.
2. **Parte inteira:** `0` sozinho, ou um dígito de `1` a `9` seguido de quaisquer dígitos (sem zeros à esquerda).
3. **Parte decimal opcional:** ponto seguido de **pelo menos um** dígito.
4. **Expoente opcional:** `e` ou `E`, sinal opcional e pelo menos um dígito.

Para cada palavra o programa mostra:

- **aceita** ou **rejeita**;
- o **tipo** do literal aceito: `inteiro`, `decimal` ou `com expoente`;
- o **caminho de estados** percorrido (ex.: `q0 → q1 → q3 → q4`).

Símbolo fora do alfabeto ou transição inexistente leva ao **estado de erro (poço)**, que está explícito no código.

## Como rodar

> Linguagem: **Python 3.10+** (sem dependências externas).

Classificar palavras digitadas (uma por linha, `Ctrl+D` / `Ctrl+Z` para encerrar):

```bash
python src/literais.py
```

Classificar as palavras de um arquivo:

```bash
python src/literais.py testes/palavras.txt
```

Rodar todos os testes (mostra esperado × obtido × se bateu):

```bash
python testes/rodar_testes.py
```

## Estrutura

```
LFA-Literais-Numericos/
  README.md            como compilar e rodar
  src/                 o código do autômato (estados, Σ, δ, q0, F e poço explícitos)
  testes/              palavras de teste e o script que roda todas de uma vez
  docs/relatorio.pdf   relatório (4 a 8 páginas)
  docs/diagrama.png    diagrama do autômato
```

## Testes obrigatórios

| palavra   | esperado | palavra | esperado |
|-----------|----------|---------|----------|
| `42`      | aceita   | `3.`    | rejeita  |
| `-0.5`    | aceita   | `.5`    | rejeita  |
| `+3.14`   | aceita   | `1e`    | rejeita  |
| `6.02e23` | aceita   | `--1`   | rejeita  |
| `1E-9`    | aceita   | `1.2.3` | rejeita  |
| `007`     | rejeita  | `0`     | aceita   |

Além destas, o grupo inclui pelo menos **20 palavras próprias** (10 aceitas e 10 rejeitadas) testando as bordas: menor palavra aceita, um símbolo a mais, um a menos, símbolo fora do alfabeto e palavra vazia.

## Regras seguidas na implementação

- Autômato **explícito** no código: conjunto de estados, alfabeto, função de transição (tabela/dicionário), estado inicial e estados finais.
- **Sem** `re`, regex ou funções prontas de parse/conversão de números.
- Estado de **erro (poço)** explícito.
- Saída com **aceita/rejeita** e **caminho de estados** para cada palavra.

## Andamento

- [x] README
- [ ] Modelagem dos estados e diagrama (`docs/diagrama.png`)
- [ ] Implementação do AFD (`src/`)
- [ ] Palavras de teste e script automático (`testes/`)
- [ ] Relatório com 5-tupla, tabela de transição e ER equivalente (`docs/relatorio.pdf`)
- [ ] _Opcional:_ hexadecimais no formato `0x1F`
