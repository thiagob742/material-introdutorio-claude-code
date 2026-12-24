#!/usr/bin/env python3
"""Hook PreToolUse: bloqueia acesso a arquivos de segredos e comandos destrutivos.

O Claude Code envia um JSON pelo stdin com tool_name e tool_input.
Sair com código 2 bloqueia a ação e devolve a mensagem (stderr) ao Claude.
Ajuste as listas abaixo à realidade do seu escritório.
"""
import json
import re
import sys

ARQUIVOS_PROTEGIDOS = [
    r"(^|[\s/'\"=])\.env(?!\.example)(\.[\w.-]+)?($|[\s'\"|;&>])",  # .env, .env.local (permite .env.example)
    r"\.(pem|key|pfx|p12)$",              # chaves privadas e certificados digitais (A1)
    r"(^|/)(secrets?|credenciais|certificados)/",
    r"id_(rsa|ed25519)",
]
COMANDOS_PERIGOSOS = [
    r"\brm\s+-[a-z]*r[a-z]*f?\s+(/|~|\*|\.)(\s|$)",   # rm -rf / ~ * .
    r"\bgit\s+push\b.*--force(?!-with-lease)",
    r"\bmkfs\b|\bdd\s+if=",
    r"\b(drop|truncate)\s+(table|database)\b",
]


def main():
    try:
        dados = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # nunca travar o Claude por erro do próprio hook
    ferramenta = dados.get("tool_name", "")
    entrada = dados.get("tool_input", {}) or {}

    if ferramenta == "Bash":
        cmd = entrada.get("command", "")
        for p in COMANDOS_PERIGOSOS:
            if re.search(p, cmd, re.IGNORECASE):
                print(f"Bloqueado pelo kit-claude-pro: comando potencialmente destrutivo ({p}). "
                      "Peça ao usuário para executar manualmente se for intencional.", file=sys.stderr)
                sys.exit(2)
        alvo = cmd
    else:
        alvo = entrada.get("file_path", "") or entrada.get("path", "")

    for p in ARQUIVOS_PROTEGIDOS:
        if re.search(p, alvo, re.IGNORECASE):
            print("Bloqueado pelo kit-claude-pro: arquivo de segredos/certificado. "
                  "Use variáveis de ambiente ou peça ao usuário as informações não sensíveis.", file=sys.stderr)
            sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
