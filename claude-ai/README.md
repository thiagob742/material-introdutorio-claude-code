# Usando o kit no app Claude (claude.ai, Desktop e celular)

Nem toda tarefa precisa do terminal. Para conversar, revisar documentos e analisar planilhas, o app do Claude resolve muito bem. Esta pasta adapta o kit para ele.

## 1. Agents viram Projetos
No app, o equivalente mais próximo de um agent é um **Projeto** com instruções próprias e arquivos de referência.

1. Em claude.ai, clique em **Projetos → Criar projeto** (ex.: "Revisor de Contratos").
2. Abra o arquivo correspondente em `instrucoes-projetos/` (ex.: `revisor-contratos.md`), copie todo o texto e cole em **Instruções do projeto**.
3. Adicione ao **Conhecimento do projeto** os materiais fixos: modelos de contrato, plano de contas, políticas, checklists (ex.: `skills/revisao-contratual/checklist.md`).
4. Toda conversa dentro do projeto já começa com esse especialista e esse contexto.

Sugestão de projetos iniciais: Contador Analista · Especialista Tributário · Revisor de Contratos · Analista FP&A · Analista de Processos.

## 2. Skills: envie os ZIPs
Primeiro gere os ZIPs (eles não ficam no repositório): na raiz do kit, rode `python3 scripts/gerar-pacote-claude-ai.py`. Os arquivos em `skills-zip/` podem ser enviados em **Configurações → Capacidades → Skills → Enviar skill** (o nome exato do menu pode variar conforme a versão do app e o plano; em contas Team/Enterprise o administrador pode precisar habilitar). Depois de enviadas, o Claude ativa cada skill sozinho quando o assunto aparece — por exemplo, ao enviar um extrato e pedir conciliação.

> Requer a ferramenta de execução de código / criação de arquivos habilitada, pois as skills rodam scripts.

## 3. Conectores (MCP no app)
Em **Configurações → Conectores** você liga Google Drive, Gmail, Google Calendar, Slack, Notion, GitHub e outros. Assim o Claude lê a planilha direto do Drive em vez de você baixar e reenviar.

## 4. Quando passar para o Claude Code
Use o Claude Code (terminal, app Desktop ou web em claude.ai/code) quando precisar:
- trabalhar com **muitos arquivos de uma pasta** de uma vez;
- **rodar scripts** e automações no seu computador ou num repositório;
- usar **subagents em paralelo**, **hooks** e **agendamentos**;
- desenvolver software.

## Regerar esta pasta
Depois de editar agents ou skills, rode na raiz do kit:
```bash
python3 scripts/gerar-pacote-claude-ai.py
```
