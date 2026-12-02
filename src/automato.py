#!/usr/bin/env python3
"""
Tema 3 - Literais numéricos: AFD que reconhece literais numéricos.

O autômato está explícito abaixo: ESTADOS, ALFABETO, DELTA (função de
transição), INICIAL, FINAIS e POCO. A leitura é feita símbolo por símbolo,
sem expressões regulares e sem funções prontas de conversão (float/int).

Uso:
    python src/automato.py                  # digita um número por linha (Ctrl+Z/Ctrl+D encerra)
    python src/automato.py arquivo.txt      # um número por linha do arquivo
"""
import sys

# ---------------------------------------------------------------------------
# Definição formal do AFD  A = (Q, Σ, δ, q0, F)
# ---------------------------------------------------------------------------

# Q: conjunto de estados (qe é o estado de erro / poço)
ESTADOS = {"q0", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "qe"}

# Significado de cada estado (o mesmo do relatório e do diagrama)
SIGNIFICADO = {
    "q0": "início: nada lido ainda",
    "q1": "li só o sinal (+ ou -); falta a parte inteira",
    "q2": "parte inteira é exatamente 0 (não aceita mais dígitos)",
    "q3": "parte inteira começou com 1-9 e aceita mais dígitos",
    "q4": "li o ponto; exige pelo menos um dígito decimal",
    "q5": "li pelo menos um dígito depois do ponto",
    "q6": "li e/E; exige sinal opcional e dígito",
    "q7": "li o sinal do expoente; exige dígito",
    "q8": "li pelo menos um dígito do expoente",
    "qe": "poço (erro): a palavra já está rejeitada",
}

# Σ: alfabeto
DIGITOS = "0123456789"
ALFABETO = set(DIGITOS) | {"+", "-", ".", "e", "E"}

# q0: estado inicial
INICIAL = "q0"

# F: estados finais, com o tipo de literal que cada um representa
FINAIS = {
    "q2": "inteiro",
    "q3": "inteiro",
    "q5": "decimal",
    "q8": "expoente",
}

# Estado de erro (poço)
POCO = "qe"


def _montar_delta():
    """Monta a tabela de transição δ como dicionário {(estado, símbolo): destino}.

    Só as transições válidas são listadas aqui; todo par (estado, símbolo)
    que não aparecer vai para o poço qe (ver a função transicao).
    """
    d = {}

    def liga(origem, simbolos, destino):
        for s in simbolos:
            d[(origem, s)] = destino

    # q0: início
    liga("q0", "+-", "q1")
    liga("q0", "0", "q2")
    liga("q0", "123456789", "q3")
    # q1: leu o sinal
    liga("q1", "0", "q2")
    liga("q1", "123456789", "q3")
    # q2: parte inteira = 0 (sem laço de dígitos -> proíbe zero à esquerda)
    liga("q2", ".", "q4")
    liga("q2", "eE", "q6")
    # q3: parte inteira começando com 1-9
    liga("q3", DIGITOS, "q3")
    liga("q3", ".", "q4")
    liga("q3", "eE", "q6")
    # q4: leu o ponto
    liga("q4", DIGITOS, "q5")
    # q5: dígitos da parte decimal
    liga("q5", DIGITOS, "q5")
    liga("q5", "eE", "q6")
    # q6: leu e/E
    liga("q6", "+-", "q7")
    liga("q6", DIGITOS, "q8")
    # q7: leu o sinal do expoente
    liga("q7", DIGITOS, "q8")
    # q8: dígitos do expoente
    liga("q8", DIGITOS, "q8")
    return d


# δ: função de transição
DELTA = _montar_delta()


def transicao(estado, simbolo):
    """δ total: símbolo fora de Σ ou transição inexistente leva ao poço."""
    if estado == POCO or simbolo not in ALFABETO:
        return POCO
    return DELTA.get((estado, simbolo), POCO)


# ---------------------------------------------------------------------------
# Reconhecimento
# ---------------------------------------------------------------------------

def reconhecer(palavra):
    """Roda o AFD na palavra, símbolo por símbolo.

    Retorna (aceita, caminho, tipo):
      aceita  -> True/False
      caminho -> lista de estados percorridos, ex.: ['q0', 'q1', 'q2']
      tipo    -> 'inteiro', 'decimal', 'expoente' ou None se rejeitada
    """
    estado = INICIAL
    caminho = [estado]
    for simbolo in palavra:
        estado = transicao(estado, simbolo)
        caminho.append(estado)
    aceita = estado in FINAIS
    tipo = FINAIS[estado] if aceita else None
    return aceita, caminho, tipo


def imprimir_tabela():
    """Mostra a tabela de transição (colunas agrupadas como no relatório)."""
    colunas = [("0", "0"), ("1-9", "1"), ("+,-", "+"), (".", "."), ("e,E", "e")]
    print("δ".ljust(12) + "".join(nome.ljust(6) for nome, _ in colunas))
    for q in ["q0", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "qe"]:
        rotulo = ("→ " if q == INICIAL else "  ") + q + (" *" if q in FINAIS else "")
        print(rotulo.ljust(12) + "".join(transicao(q, s).ljust(6) for _, s in colunas))
    print("(→ inicial, * final; o que não está na tabela vai para qe)\n")


def mostrar(palavra):
    aceita, caminho, tipo = reconhecer(palavra)
    exibida = palavra if palavra else "ε (vazia)"
    resultado = f"ACEITA ({tipo})" if aceita else "REJEITA"
    print(f"{exibida}: {resultado}")
    print("   caminho: " + " → ".join(caminho))


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            linhas = [linha.rstrip("\r\n") for linha in f]
        for linha in linhas:
            mostrar(linha)
        return

    imprimir_tabela()
    print("Digite um número por linha (Ctrl+Z e Enter no Windows / Ctrl+D no Linux para sair):")
    for linha in sys.stdin:
        mostrar(linha.rstrip("\r\n"))


if __name__ == "__main__":
    main()
