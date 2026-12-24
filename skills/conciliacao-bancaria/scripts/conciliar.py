#!/usr/bin/env python3
"""Conciliação bancária em camadas — somente biblioteca padrão.

Entrada: dois CSV (extrato do banco e razão/ERP) com colunas
    data;descricao;documento;valor
Saída: conciliados.csv, pendentes_banco.csv, pendentes_razao.csv, resumo.md

Camadas de matching (cada par registra a regra usada):
  1. valor + data + documento iguais
  2. valor igual + data dentro da tolerância (dias corridos)
  3. valor igual + descrição semelhante (sem olhar data)
  4. (opcional --agrupar) 1 lançamento do banco = soma de 2 ou 3 do razão, ou vice-versa
"""
import argparse
import csv
import difflib
import itertools
import os
import re
import sys
from datetime import date, datetime


def ler_valor(txt: str) -> int:
    """Converte '1.234,56', '-1234.56', '(1.234,56)' ou 'R$ 10,00' em centavos."""
    t = txt.strip().replace("R$", "").replace(" ", "")
    negativo = t.startswith("-") or (t.startswith("(") and t.endswith(")"))
    t = t.strip("-()")
    if "," in t:  # formato brasileiro
        t = t.replace(".", "").replace(",", ".")
    inteiro, _, dec = t.partition(".")
    dec = (dec + "00")[:2]
    centavos = int(inteiro or "0") * 100 + int(dec)
    return -centavos if negativo else centavos


def ler_data(txt: str) -> date:
    txt = txt.strip()
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d/%m/%y", "%d-%m-%Y"):
        try:
            return datetime.strptime(txt, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"data inválida: {txt!r}")


def ler_csv(caminho: str, origem: str) -> list:
    with open(caminho, encoding="utf-8-sig", errors="replace") as f:
        amostra = f.read(2048)
        f.seek(0)
        sep = ";" if amostra.count(";") >= amostra.count(",") else ","
        linhas = []
        for i, r in enumerate(csv.DictReader(f, delimiter=sep), start=2):
            r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
            try:
                linhas.append({
                    "id": f"{origem}{i}",
                    "data": ler_data(r["data"]),
                    "descricao": r.get("descricao", ""),
                    "documento": r.get("documento", ""),
                    "valor": ler_valor(r["valor"]),
                })
            except (KeyError, ValueError) as e:
                print(f"[aviso] {caminho} linha {i} ignorada: {e}", file=sys.stderr)
    return linhas


def normalizar(desc: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", desc.lower())


def brl(centavos: int) -> str:
    s = f"{abs(centavos) / 100:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"-R$ {s}" if centavos < 0 else f"R$ {s}"


def conciliar(banco, razao, tolerancia, agrupar):
    pares, usados_b, usados_r = [], set(), set()

    def casar(regra, cond):
        for b in banco:
            if b["id"] in usados_b:
                continue
            for r in razao:
                if r["id"] in usados_r or r["valor"] != b["valor"]:
                    continue
                if cond(b, r):
                    pares.append((regra, [b], [r]))
                    usados_b.add(b["id"])
                    usados_r.add(r["id"])
                    break

    casar("1-valor+data+documento",
          lambda b, r: b["data"] == r["data"] and b["documento"] and b["documento"] == r["documento"])
    casar("1b-valor+data", lambda b, r: b["data"] == r["data"])
    casar(f"2-valor+data(±{tolerancia}d)", lambda b, r: abs((b["data"] - r["data"]).days) <= tolerancia)
    casar("3-valor+descricao",
          lambda b, r: difflib.SequenceMatcher(None, normalizar(b["descricao"]),
                                               normalizar(r["descricao"])).ratio() >= 0.6)

    if agrupar:
        for lado_um, lado_muitos, usa_um, usa_muitos, inverter in (
            (banco, razao, usados_b, usados_r, False),
            (razao, banco, usados_r, usados_b, True),
        ):
            for u in lado_um:
                if u["id"] in usa_um:
                    continue
                candidatos = [m for m in lado_muitos if m["id"] not in usa_muitos
                              and abs((m["data"] - u["data"]).days) <= tolerancia + 5
                              and (m["valor"] > 0) == (u["valor"] > 0)][:25]
                achou = None
                for n in (2, 3):
                    for combo in itertools.combinations(candidatos, n):
                        if sum(c["valor"] for c in combo) == u["valor"]:
                            achou = combo
                            break
                    if achou:
                        break
                if achou:
                    usa_um.add(u["id"])
                    usa_muitos.update(c["id"] for c in achou)
                    b, r = (list(achou), [u]) if inverter else ([u], list(achou))
                    pares.append((f"4-agrupamento 1:{len(achou)}", b, r))

    pend_b = [b for b in banco if b["id"] not in usados_b]
    pend_r = [r for r in razao if r["id"] not in usados_r]
    return pares, pend_b, pend_r


def gravar(saida, pares, pend_b, pend_r, banco, razao):
    os.makedirs(saida, exist_ok=True)
    campos = ["data", "descricao", "documento", "valor"]

    def linha(x):
        return [x["data"].strftime("%d/%m/%Y"), x["descricao"], x["documento"], brl(x["valor"])]

    with open(os.path.join(saida, "conciliados.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["regra", "lado"] + campos)
        for regra, bs, rs in pares:
            for b in bs:
                w.writerow([regra, "banco"] + linha(b))
            for r in rs:
                w.writerow([regra, "razao"] + linha(r))
    for nome, itens in (("pendentes_banco.csv", pend_b), ("pendentes_razao.csv", pend_r)):
        with open(os.path.join(saida, nome), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(campos)
            for x in itens:
                w.writerow(linha(x))

    tb, tr = sum(x["valor"] for x in banco), sum(x["valor"] for x in razao)
    spb, spr = sum(x["valor"] for x in pend_b), sum(x["valor"] for x in pend_r)
    regras = {}
    for regra, _, _ in pares:
        regras[regra] = regras.get(regra, 0) + 1
    resumo = [
        "# Resumo da conciliação", "",
        f"- Movimento do banco: {brl(tb)} ({len(banco)} lançamentos)",
        f"- Movimento do razão: {brl(tr)} ({len(razao)} lançamentos)",
        f"- Diferença de movimentos: {brl(tb - tr)}", "",
        f"- Pares conciliados: {len(pares)}",
        *[f"  - {k}: {v}" for k, v in sorted(regras.items())], "",
        f"- Pendentes no banco: {len(pend_b)} itens, {brl(spb)}",
        f"- Pendentes no razão: {len(pend_r)} itens, {brl(spr)}",
        f"- Prova: pendentes banco − pendentes razão = {brl(spb - spr)} (deve igualar a diferença de movimentos)",
    ]
    texto = "\n".join(resumo)
    with open(os.path.join(saida, "resumo.md"), "w", encoding="utf-8") as f:
        f.write(texto + "\n")
    return texto


def main():
    p = argparse.ArgumentParser(description="Conciliação bancária em camadas")
    p.add_argument("--banco", required=True)
    p.add_argument("--razao", required=True)
    p.add_argument("--saida", default="saida")
    p.add_argument("--tolerancia-dias", type=int, default=3)
    p.add_argument("--agrupar", action="store_true", help="tenta matches 1:2 e 1:3")
    a = p.parse_args()
    banco, razao = ler_csv(a.banco, "B"), ler_csv(a.razao, "R")
    pares, pend_b, pend_r = conciliar(banco, razao, a.tolerancia_dias, a.agrupar)
    print(gravar(a.saida, pares, pend_b, pend_r, banco, razao))


if __name__ == "__main__":
    main()
