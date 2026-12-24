# Comece aqui

Este repositório é um kit para aprender a usar o Claude e o Claude Code em contabilidade, financeiro, jurídico, desenvolvimento de software e automação. O jeito mais fácil de começar é deixar o próprio Claude te apresentar o material.

## 1. Instale o Claude Code (se ainda não tiver)

- macOS, Linux ou WSL: `curl -fsSL https://claude.ai/install.sh | bash`
- Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`

Você precisa de uma conta Claude (Pro, Max, Team ou Enterprise) ou de uma chave da API. Na primeira vez que rodar `claude`, ele pede o login.

## 2. Clone o repositório e abra o Claude dentro dele

```bash
git clone https://github.com/thiagob742/material-introdutorio-claude-code.git
cd material-introdutorio-claude-code
claude
```

## 3. Cole este prompt no Claude

```text
Acabei de clonar este repositório. Ele é um kit de introdução ao Claude Code para contabilidade, financeiro, jurídico, software e automação. Quero que você seja meu guia para começar.

1. Leia o README.md, o COMECE-AQUI.md, o workflows/WORKFLOW.md e o workflows/TRILHA-30-DIAS.md. Dê uma olhada também nas pastas agents/, skills/, templates/, hooks/ e guia/. Não altere nenhum arquivo nesta etapa.

2. Antes do passo a passo, me faça de uma vez só estas perguntas: em qual área eu trabalho, qual sistema operacional eu uso, se já programo ou só uso Excel, e se prefiro instalar os agents para todos os meus projetos ou só para testar.

3. Com as minhas respostas, me entregue:
   a) Um overview curto do que tem no kit: os agents (agrupados por área), as skills, os templates de CLAUDE.md, o hook de proteção e o guia interativo. Destaque o que é mais útil para a minha área.
   b) Um passo a passo para importar os agents e as skills. Explique as duas opções do README (instalar como plugin com /plugin, que também ativa o hook de proteção, ou rodar o script em scripts/), recomende uma para mim e diga como conferir depois com /agents. Não instale nada sem eu confirmar.
   c) Como abrir o guia de estudo interativo (guia/index.html) no meu navegador, com o comando certo para o meu sistema operacional, e o que vou encontrar em cada seção.
   d) Como seguir a trilha de 30 dias: o que fazer hoje (dia 1) e nesta primeira semana.
   e) Uma primeira tarefa prática de 10 minutos para eu ver o kit funcionando. Por exemplo, rodar a skill de conciliação bancária com os arquivos de exemplo em skills/conciliacao-bancaria/exemplos/, ou a tarefa equivalente para a minha área.

4. No final, ofereça criar o meu CLAUDE.md pessoal (~/.claude/CLAUDE.md) a partir de templates/usuario-global/CLAUDE.md, personalizado com as minhas respostas. Só crie se eu disser que sim.

Responda em português, em passos numerados, com os comandos prontos para copiar.
```

## Prefere não usar o terminal?

- Abra direto o arquivo `guia/index.html` no navegador (dê dois cliques nele) para estudar o guia interativo.
- Para usar os agents no app Claude (claude.ai), siga o `claude-ai/README.md`: cada agent vira um Projeto.
- O Claude Code também funciona no navegador, em [claude.ai/code](https://claude.ai/code): conecte sua conta do GitHub, escolha este repositório e cole o mesmo prompt.
