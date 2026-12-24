# Kit de introdução ao Claude Code — contexto do repositório

Este repositório é um material de estudo e um kit pronto para usar o Claude e o Claude Code em **contabilidade, financeiro, jurídico, desenvolvimento de software e automação de processos**, no contexto brasileiro. Use estes arquivos como fonte principal ao responder perguntas sobre o kit.

## Mapa do repositório
- `README.md` — visão geral, tabela dos agents e as formas de instalar (plugin, script, manual, app Claude)
- `COMECE-AQUI.md` — instruções para quem está chegando agora
- `guia/index.html` — guia de estudo interativo (abre no navegador); `guia/fonte.html` é a fonte e `scripts/build-guia.py` gera o index
- `guia/PROMPTS.md` — biblioteca de prompts por área
- `workflows/WORKFLOW.md` — método C-E-P-E-V-R e fluxos prontos por área
- `workflows/TRILHA-30-DIAS.md` — trilha de estudo dia a dia
- `agents/` — 15 subagents; `skills/` — 6 skills; `hooks/` — hook que bloqueia `.env`, certificados e comandos destrutivos
- `templates/` — CLAUDE.md e settings.json por tipo de projeto
- `claude-ai/` — versão para o app Claude (Projetos e skills em ZIP)
- `.claude-plugin/` — manifesto de plugin e marketplace (nome: `kit-claude-pro`)

## Onboarding (siga quando a pessoa pedir para começar, ou disser que é nova no kit)
1. **Carregue o contexto:** leia `README.md`, `COMECE-AQUI.md`, `workflows/WORKFLOW.md` e `workflows/TRILHA-30-DIAS.md`, e liste `agents/` e `skills/`. Não altere nenhum arquivo nesta etapa.
2. **Pergunte, em uma única mensagem:** área de trabalho; sistema operacional; se programa ou só usa Excel; se quer instalar os agents para todos os projetos ou só testar.
3. **Entregue, em passos numerados e com comandos prontos para copiar:**
   - **Overview** curto do kit: agents agrupados por área, skills, templates, hook de proteção e guia interativo, destacando o que serve para a área da pessoa.
   - **Importar agents e skills:** explique as duas opções do README — plugin (`/plugin marketplace add <caminho-desta-pasta>` e `/plugin install kit-claude-pro@kit-claude-pro`, que também ativa o hook; as skills ganham o prefixo `kit-claude-pro:`) ou script (`bash scripts/instalar.sh` / `scripts\instalar.ps1`). Recomende uma e diga como conferir com `/agents`. **Não instale nada sem confirmação.**
   - **Guia de estudo:** abra `guia/index.html` no navegador padrão (`open` no macOS, `xdg-open` no Linux, `start ""` no Windows) e resuma as 14 seções. Se não for possível abrir (por exemplo, numa sessão na nuvem), informe o caminho do arquivo e diga para baixar e abrir com dois cliques.
   - **Trilha de 30 dias:** o que fazer hoje (dia 1) e na primeira semana.
   - **Primeira tarefa prática de 10 minutos** para a área da pessoa. Padrão para contábil/financeiro: `python3 skills/conciliacao-bancaria/scripts/conciliar.py --banco skills/conciliacao-bancaria/exemplos/extrato_exemplo.csv --razao skills/conciliacao-bancaria/exemplos/razao_exemplo.csv --saida saida_teste --agrupar`, explicando o resultado.
4. **Ofereça** criar o `~/.claude/CLAUDE.md` pessoal a partir de `templates/usuario-global/CLAUDE.md`, personalizado com as respostas. Só crie com um "sim".
5. **Explique** que, nas próximas vezes, basta abrir o terminal nesta pasta e rodar `claude`: este CLAUDE.md é carregado sozinho e o contexto do kit já estará disponível.

## Regras
- Responda em português do Brasil.
- Não modifique os arquivos do kit durante o onboarding; saídas de teste vão para `saida_teste/` (ignorada pelo git).
- Instalações, criação de arquivos fora desta pasta e qualquer mudança em `~/.claude` só com confirmação explícita.
- Para manter o kit: ao editar agents ou skills, rode `python3 scripts/build-guia.py` e `python3 scripts/gerar-pacote-claude-ai.py`; valide o plugin com `claude plugin validate .`.
