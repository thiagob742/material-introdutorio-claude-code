#!/usr/bin/env python3
"""Gera a versão do kit para o app Claude (claude.ai / Desktop / mobile):
- claude-ai/instrucoes-projetos/<agent>.md  -> texto para colar nas instruções de um Projeto
- claude-ai/skills-zip/<skill>.zip          -> arquivo para enviar em Configurações > Capacidades > Skills
Rode a partir da raiz do kit:  python3 scripts/gerar-pacote-claude-ai.py
"""
import pathlib, re, zipfile

KIT = pathlib.Path(__file__).resolve().parent.parent
OUT = KIT / "claude-ai"
(OUT / "instrucoes-projetos").mkdir(parents=True, exist_ok=True)
(OUT / "skills-zip").mkdir(parents=True, exist_ok=True)

for ag in sorted((KIT / "agents").glob("*.md")):
    txt = ag.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    meta, corpo = m.group(1), m.group(2).strip()
    desc = re.search(r"^description:\s*(.*)$", meta, re.M).group(1)
    (OUT / "instrucoes-projetos" / ag.name).write_text(
        f"<!-- Projeto sugerido: {ag.stem} | Quando usar: {desc} -->\n\n{corpo}\n", encoding="utf-8")

for sk in sorted(p for p in (KIT / "skills").iterdir() if p.is_dir()):
    with zipfile.ZipFile(OUT / "skills-zip" / f"{sk.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(sk.rglob("*")):
            if f.is_file() and "saida_teste" not in f.parts and "__pycache__" not in f.parts:
                z.write(f, pathlib.Path(sk.name) / f.relative_to(sk))
print("Gerado em", OUT)
