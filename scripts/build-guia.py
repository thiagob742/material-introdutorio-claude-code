#!/usr/bin/env python3
"""Gera guia/index.html a partir de guia/fonte.html, injetando agents, skills e a trilha
lidos dos próprios arquivos do kit. Rode da raiz do kit:  python3 scripts/build-guia.py
"""
import json, pathlib, re

KIT = pathlib.Path(__file__).resolve().parent.parent
AREAS = {
    "contador-analista": ["Contábil"], "especialista-tributario": ["Contábil"], "conciliador": ["Contábil"],
    "analista-fpa": ["Financeiro"], "controller-auditor": ["Contábil", "Financeiro"],
    "revisor-contratos": ["Jurídico"], "pesquisador-juridico": ["Jurídico"], "compliance-lgpd": ["Jurídico", "Software"],
    "arquiteto-software": ["Software", "Automação"], "revisor-codigo": ["Software"], "engenheiro-testes": ["Software"],
    "engenheiro-dados": ["Software", "Financeiro"], "analista-processos": ["Automação"],
    "engenheiro-automacao": ["Automação"], "redator-tecnico": ["Contábil", "Financeiro", "Jurídico", "Software", "Automação"],
}


def front(txt):
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    return dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M)) if m else {}


def j(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


agents = []
for f in sorted((KIT / "agents").glob("*.md")):
    t = f.read_text(encoding="utf-8")
    fm = front(t)
    short = re.split(r"(?<=\.)\s", fm["description"])[0]
    agents.append({"name": fm["name"], "model": fm.get("model", "inherit"), "tools": fm.get("tools", ""),
                   "short": short, "area": AREAS.get(fm["name"], ["Todos"]), "content": t})

skills = []
for f in sorted((KIT / "skills").glob("*/SKILL.md")):
    fm = front(f.read_text(encoding="utf-8"))
    skills.append({"name": fm["name"], "description": fm["description"]})

trilha, atual = [], None
for linha in (KIT / "workflows" / "TRILHA-30-DIAS.md").read_text(encoding="utf-8").splitlines():
    if linha.startswith("## "):
        atual = {"semana": linha[3:].strip(), "dias": []}
        trilha.append(atual)
    m = re.match(r"- \[ \] \*\*(.+?)\*\*\s*(.*)", linha)
    if m and atual:
        texto = re.sub(r"`([^`]*)`", r"\1", m.group(2))
        atual["dias"].append({"titulo": m.group(1).rstrip("."), "texto": texto})

html = (KIT / "guia" / "fonte.html").read_text(encoding="utf-8")
html = html.replace("{{AGENTS_JSON}}", j(agents)).replace("{{SKILLS_JSON}}", j(skills)).replace("{{TRILHA_JSON}}", j(trilha))
(KIT / "guia" / "index.html").write_text(html, encoding="utf-8")
print(f"guia/index.html gerado: {len(agents)} agents, {len(skills)} skills, {sum(len(w['dias']) for w in trilha)} etapas na trilha")
