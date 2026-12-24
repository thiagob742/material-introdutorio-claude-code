# Projeto: <nome> — memória do projeto
# Dica: rode /init no Claude Code para gerar uma primeira versão a partir do código e depois ajuste com este modelo.

## O que é
<1-2 frases: o que o sistema/automação faz e para quem>

## Stack
- Linguagem: <Python 3.12 | Node 20 | ...> · Framework: <FastAPI | Django | Next.js | ...>
- Banco: <PostgreSQL | SQL Server | SQLite> · Infra: <onde roda>
- Integrações: <ERP X via API REST, banco Y via CNAB, Google Sheets, ...>

## Comandos
- Instalar: `<comando>`
- Rodar local: `<comando>`
- Testes: `<comando>` (rode SEMPRE antes de declarar uma tarefa concluída)
- Lint/format: `<comando>`

## Arquitetura
- `src/` — <...>
- `tests/` — <...>
- Decisões registradas em `docs/adr/`

## Convenções
- Nomes de domínio em português (ex.: `nota_fiscal`, `lancamento`); código e infraestrutura em inglês
- Dinheiro sempre em `Decimal` (ou centavos inteiros); nunca float
- Datas em UTC no banco; exibição em America/Sao_Paulo
- Commits pequenos, mensagem no imperativo

## Regras
- Segredos só em `.env` (nunca commitado). Atualize `.env.example` ao criar variável nova.
- Toda automação que grava/envia/paga tem `--dry-run`.
- Logs sem dados pessoais.
- Depois de mudanças não triviais, peça revisão ao agente `revisor-codigo`.
- Planos para features grandes: use Plan Mode e o agente `arquiteto-software`.

## Aprendizados
- <data>: <ex.: API do ERP limita 60 req/min — usar retry com backoff>
