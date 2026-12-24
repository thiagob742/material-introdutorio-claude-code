# Kit Claude Pro — contabilidade, financeiro, jurídico, software e automação

Material de introdução e kit pronto para importar no Claude: **15 agents especialistas**, **6 skills** (incluindo um script real de conciliação bancária), **hook de proteção**, **templates de memória (CLAUDE.md)**, **workflow** e **trilha de 30 dias**.

> Primeira vez aqui? Siga o [COMECE-AQUI.md](COMECE-AQUI.md): ele traz um prompt para o Claude te apresentar o kit passo a passo. O guia interativo fica em `guia/index.html` (abra no navegador).

## O que tem aqui

```
material-introdutorio-claude-code/
├── guia/
│   ├── index.html            ← guia interativo (comece aqui)
│   └── PROMPTS.md            ← biblioteca de prompts por área
├── workflows/
│   ├── WORKFLOW.md           ← método C-E-P-E-V-R + fluxos prontos por área
│   └── TRILHA-30-DIAS.md     ← primeiros passos, dia a dia
├── agents/                   ← 15 subagents (arquivos .md)
├── skills/                   ← 6 skills (pastas com SKILL.md)
├── hooks/                    ← hook que bloqueia .env, certificados e comandos destrutivos
├── templates/                ← CLAUDE.md e settings.json para cada tipo de projeto
├── claude-ai/                ← versão para o app Claude (Projetos + skills em ZIP)
├── scripts/                  ← instaladores e gerador do pacote claude-ai
└── .claude-plugin/           ← permite instalar tudo como plugin
```

### Agents
| Área | Agent | Para quê |
|---|---|---|
| Contábil | `contador-analista` | Lançamentos, balancetes, CPC, notas explicativas |
| Contábil | `especialista-tributario` | Regimes, apurações, Reforma Tributária (IBS/CBS), SPED |
| Contábil | `conciliador` | Conciliação bancária, cartões, contas a pagar/receber |
| Financeiro | `analista-fpa` | Orçamento, forecast, fluxo de caixa, DRE gerencial, indicadores |
| Financeiro | `controller-auditor` | Revisão cética (somente leitura) antes de entregar |
| Jurídico | `revisor-contratos` | Matriz de riscos, lacunas, redações alternativas |
| Jurídico | `pesquisador-juridico` | Legislação e jurisprudência com fontes verificáveis |
| Jurídico | `compliance-lgpd` | Mapeamento de dados pessoais, bases legais, RIPD |
| Software | `arquiteto-software` | Planejar antes de codar, ADRs |
| Software | `revisor-codigo` | Bugs, segurança, dados pessoais em log (somente leitura) |
| Software | `engenheiro-testes` | TDD, casos de borda fiscais/financeiros |
| Dados | `engenheiro-dados` | Planilhas, XML NF-e, SPED, OFX, CNAB, SQL, ETL |
| Automação | `analista-processos` | AS-IS/TO-BE, ROI, o que automatizar |
| Automação | `engenheiro-automacao` | Scripts, APIs, agendamentos, Claude headless |
| Todas | `redator-tecnico` | Relatórios, e-mails, POPs, READMEs |

### Skills (viram comandos `/nome`)
`fechamento-mensal` · `conciliacao-bancaria` · `revisao-contratual` · `fluxo-caixa-13-semanas` · `automatizar-processo` · `preparar-projeto`

---

## Instalação

### Opção A — Como plugin (recomendado: inclui o hook de proteção)
Pelo diretório local:
```
claude
/plugin marketplace add ./material-introdutorio-claude-code
/plugin install kit-claude-pro@kit-claude-pro
```
Ou direto do GitHub, sem clonar:
```
/plugin marketplace add thiagob742/material-introdutorio-claude-code
/plugin install kit-claude-pro@kit-claude-pro
```
Em plugins, os nomes ganham prefixo: a skill aparece como `/kit-claude-pro:fechamento-mensal`. Para atualizar, rode `/plugin` e atualize o marketplace.

### Opção B — Script (agents e skills no seu usuário)
```bash
bash scripts/instalar.sh                 # macOS / Linux → ~/.claude
bash scripts/instalar.sh ./meu-projeto   # só para um projeto
```
```powershell
powershell -ExecutionPolicy Bypass -File scripts\instalar.ps1   # Windows
```
O script não sobrescreve arquivos que você já tenha.

### Opção C — Manual
Copie `agents/*.md` para `~/.claude/agents/` e as pastas de `skills/` para `~/.claude/skills/` (ou para `.claude/` dentro de um projeto, para compartilhar com o time via git).

### Opção D — App Claude (sem terminal)
Veja `claude-ai/README.md`: cada agent vira um Projeto e cada skill é enviada como ZIP (gere os ZIPs com `python3 scripts/gerar-pacote-claude-ai.py`).

### Conferir
No Claude Code: `/agents` lista os agents; digite `/` para ver as skills; `/plugin` mostra plugins; `/mcp` mostra servidores MCP.

---

## Requisitos
- Claude Code instalado e conta Claude (Pro, Max, Team ou Enterprise) ou chave da API
- Python 3.9+ para o script de conciliação e o hook (no Windows, se `python3` não existir, ajuste o comando em `hooks/hooks.json` para `python` ou `py`)

## Personalize
- Os agents são texto: edite à vontade (tom, normas, formato de entrega).
- Ajuste as listas de bloqueio em `hooks/proteger_arquivos.py`.
- Depois de editar, rode `python3 scripts/gerar-pacote-claude-ai.py` para atualizar a versão do app e `python3 scripts/build-guia.py` para atualizar o guia.

## Aviso importante
O Claude é uma ferramenta de apoio. Lançamentos, apurações, pareceres, peças e código em produção continuam sob a responsabilidade do profissional habilitado. Confira normas e jurisprudência nas fontes oficiais e trate dados de clientes conforme a LGPD e o sigilo profissional.
