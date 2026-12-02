#!/usr/bin/env python3
"""
Roda todas as palavras de testes/palavras.txt no autômato e mostra,
para cada uma: esperado, obtido e se bateu (OK / ERRO).

Uso (a partir da raiz do projeto ou de qualquer pasta):
    python testes/rodar_testes.py            # testa o código de src/
    python testes/rodar_testes.py -v         # mostra também o caminho de estados
    python testes/rodar_testes.py --ref      # testa o AFD de referência (valida o palavras.txt)

CONTRATO com o código de src/  (ajuste as 2 constantes abaixo se o nome for outro):
    src/automato.py  deve ter  reconhecer(palavra: str)  que retorna
        (aceita: bool, caminho: list[str], tipo: str | None)
    - tipo: "inteiro", "decimal" ou "expoente" (se aceita; None se rejeita)
    - também são aceitos: apenas bool, ou dict com chaves aceita/caminho/tipo.
O código de teste não usa expressões regulares.
"""
import importlib
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ARQUIVO_PALAVRAS = os.path.join(AQUI, "palavras.txt")

MODULO = "automato"      # src/automato.py
FUNCAO = "reconhecer"    # def reconhecer(palavra) -> (aceita, caminho, tipo)


def carregar_palavras(caminho=ARQUIVO_PALAVRAS):
    casos = []
    with open(caminho, encoding="utf-8") as f:
        for numero, linha in enumerate(f, start=1):
            linha = linha.rstrip("\r\n")
            if not linha.strip() or linha.lstrip().startswith("#"):
                continue
            partes = linha.split(";", 4)
            if len(partes) < 4 or partes[0] not in ("aceita", "rejeita"):
                raise ValueError(f"palavras.txt, linha {numero}: formato inválido: {linha!r}")
            esperado, palavra, tipo, origem = partes[0], partes[1], partes[2], partes[3]
            obs = partes[4] if len(partes) > 4 else ""
            if palavra == "<vazia>":
                palavra = ""
            casos.append({"esperado": esperado, "palavra": palavra, "tipo": tipo,
                          "origem": origem, "obs": obs})
    return casos


def obter_reconhecedor(usar_ref):
    if usar_ref:
        sys.path.insert(0, AQUI)
        return importlib.import_module("afd_referencia").reconhecer
    sys.path.insert(0, os.path.join(RAIZ, "src"))
    try:
        modulo = importlib.import_module(MODULO)
        return getattr(modulo, FUNCAO)
    except (ImportError, AttributeError) as erro:
        sys.exit(f"Não consegui carregar src/{MODULO}.py::{FUNCAO}() ({erro}).\n"
                 f"Ajuste MODULO/FUNCAO no topo de rodar_testes.py ou use --ref.")


def normalizar(resultado):
    """Aceita bool, tupla/lista (aceita, caminho, tipo) ou dict."""
    aceita = caminho = tipo = None
    if isinstance(resultado, bool):
        aceita = resultado
    elif isinstance(resultado, dict):
        aceita, caminho, tipo = (resultado.get("aceita"), resultado.get("caminho"),
                                 resultado.get("tipo"))
    elif isinstance(resultado, (tuple, list)) and resultado:
        aceita = resultado[0]
        caminho = resultado[1] if len(resultado) > 1 else None
        tipo = resultado[2] if len(resultado) > 2 else None
    else:
        raise TypeError(f"retorno inesperado: {resultado!r}")
    return bool(aceita), caminho, tipo


def main():
    verboso = "-v" in sys.argv
    reconhecer = obter_reconhecedor("--ref" in sys.argv)
    casos = carregar_palavras()

    print(f"{'#':>2}  {'palavra':<14} {'esperado':<9} {'obtido':<9} {'tipo':<10} resultado")
    print("-" * 62)
    erros = 0
    for i, c in enumerate(casos, start=1):
        try:
            aceita, caminho, tipo = normalizar(reconhecer(c["palavra"]))
            obtido = "aceita" if aceita else "rejeita"
            tipo_txt = str(tipo).lower() if (aceita and tipo) else "-"
            ok = obtido == c["esperado"]
            if ok and aceita and tipo and c["tipo"]:
                ok = c["tipo"] in tipo_txt
        except Exception as e:  # erro de execução conta como falha
            obtido, tipo_txt, caminho, ok = f"EXC:{type(e).__name__}", "-", None, False
        erros += 0 if ok else 1
        mostrada = c["palavra"] if c["palavra"] else "ε (vazia)"
        print(f"{i:>2}  {mostrada:<14} {c['esperado']:<9} {obtido:<9} {tipo_txt:<10} "
              f"{'OK' if ok else 'ERRO'}")
        if verboso and caminho:
            print("      caminho: " + " → ".join(map(str, caminho)))
        if not ok and c["tipo"]:
            print(f"      (tipo esperado: {c['tipo']})")

    total = len(casos)
    print("-" * 62)
    print(f"{total - erros}/{total} testes OK" + ("" if not erros else f"  —  {erros} ERRO(S)"))
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
