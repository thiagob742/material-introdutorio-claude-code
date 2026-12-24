# Comece aqui

Este repositório é um kit para aprender a usar o Claude e o Claude Code em contabilidade, financeiro, jurídico, desenvolvimento de software e automação. Você não precisa clonar nada à mão: o próprio Claude baixa o material, carrega o contexto e te guia.

## 1. Instale o Claude Code (se ainda não tiver)

- macOS, Linux ou WSL: `curl -fsSL https://claude.ai/install.sh | bash`
- Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`

Você precisa de uma conta Claude (Pro, Max, Team ou Enterprise) ou de uma chave da API. Na primeira vez que rodar `claude`, ele pede o login.

## 2. Abra o Claude na pasta onde quer guardar o material

```bash
cd ~/Documentos     # ou qualquer pasta sua
claude
```

## 3. Cole este prompt

```text
Quero começar a estudar o kit de introdução ao Claude Code do repositório https://github.com/thiagob742/material-introdutorio-claude-code. Faça tudo por mim, nesta ordem:

1. Baixe o material na pasta atual:
   - Se a pasta material-introdutorio-claude-code já existir, entre nela e rode git pull.
   - Senão, rode: git clone https://github.com/thiagob742/material-introdutorio-claude-code.git
   - Se o git não estiver instalado, baixe https://github.com/thiagob742/material-introdutorio-claude-code/archive/refs/heads/main.zip, extraia e renomeie a pasta para material-introdutorio-claude-code.
   - Se der erro de acesso (404 ou pedido de senha), pare e me avise que o repositório pode estar privado.

2. Entre na pasta material-introdutorio-claude-code e leia o CLAUDE.md dela. Ele descreve o kit e traz uma seção "Onboarding". A partir de agora, use esse repositório como contexto para tudo o que eu perguntar.

3. Siga a seção "Onboarding" do CLAUDE.md: leia o material, me faça as perguntas, depois me dê o overview do kit, o passo a passo para importar os agents e as skills, abra o guia de estudo (guia/index.html) no meu navegador, me diga o que fazer no dia 1 da trilha de 30 dias e proponha uma primeira tarefa prática.

Não instale nada e não crie arquivos fora dessa pasta sem me perguntar antes. Responda em português.
```

O Claude vai pedir permissão para rodar o `git clone` e outros comandos. Leia e aprove.

## Nas próximas vezes

Entre na pasta e abra o Claude. O `CLAUDE.md` do repositório é carregado sozinho, e o contexto do kit já estará disponível:

```bash
cd ~/Documentos/material-introdutorio-claude-code
claude
```

## Prefere não usar o terminal?

- **Claude Code no navegador:** em [claude.ai/code](https://claude.ai/code), conecte sua conta do GitHub, escolha este repositório e escreva "quero começar, siga o Onboarding do CLAUDE.md".
- **Só o guia:** baixe o repositório (botão **Code → Download ZIP** no GitHub) e abra `guia/index.html` com dois cliques.
- **App Claude (claude.ai):** siga o `claude-ai/README.md`; cada agent vira um Projeto.
