# Trilha de 30 dias com Claude Code

Cada dia leva de 20 a 45 minutos. Marque `[x]` ao concluir. O guia interativo (`guia/index.html`) tem a mesma trilha com progresso salvo no navegador.

## Semana 1 — Fundamentos (conversar bem e confiar com método)
- [ ] **Dia 1 — Instalar.** Instale o Claude Code (`curl -fsSL https://claude.ai/install.sh | bash` no macOS/Linux, ou o instalador para Windows indicado na documentação oficial) e faça login com sua conta Claude. Rode `claude` numa pasta de teste e pergunte "o que tem nesta pasta?".
- [ ] **Dia 2 — Prompt bem feito.** Reescreva 3 pedidos que você faria a um estagiário usando a estrutura Papel → Contexto → Tarefa → Formato → Restrições (veja `guia/PROMPTS.md`). Compare as respostas.
- [ ] **Dia 3 — Arquivos e @menções.** Coloque uma planilha de exemplo na pasta e peça uma análise citando `@arquivo.xlsx`. Peça para ele gerar um gráfico com Python.
- [ ] **Dia 4 — Modos e permissões.** Experimente `Shift+Tab` (normal → aceitar edições → plan mode). Rode `/permissions` e veja o que está liberado.
- [ ] **Dia 5 — Plan Mode.** Peça uma tarefa de 5+ passos em Plan Mode, edite o plano, aprove e acompanhe.
- [ ] **Dia 6 — Contexto.** Use `/context` para ver o consumo, `/compact` para resumir e `/clear` para recomeçar. Use `Esc Esc` para voltar a um ponto anterior.
- [ ] **Dia 7 — Revisão.** Escreva em 5 linhas o que funcionou e o que não funcionou. Isso vira seu primeiro CLAUDE.md.

## Semana 2 — Memória e especialistas
- [ ] **Dia 8 — CLAUDE.md global.** Copie `templates/usuario-global/CLAUDE.md` para `~/.claude/CLAUDE.md` e personalize.
- [ ] **Dia 9 — CLAUDE.md de projeto.** Escolha um cliente/projeto real (com dados anonimizados se necessário) e rode a skill `preparar-projeto`.
- [ ] **Dia 10 — Instalar o kit.** Rode `scripts/instalar.sh` (ou instale como plugin). Confira com `/agents` e `/skills` (ou digite `/` para ver a lista).
- [ ] **Dia 11 — Primeiro agent.** Peça uma tarefa da sua área citando o agent ("use o agente revisor-contratos para..."). Observe como ele trabalha numa janela de contexto separada.
- [ ] **Dia 12 — Auditor.** Peça ao `controller-auditor` (ou `revisor-codigo`) para revisar a entrega do dia anterior. Quantos achados?
- [ ] **Dia 13 — Primeira skill na prática.** Rode `/conciliacao-bancaria` com os arquivos de exemplo e depois com um extrato real anonimizado.
- [ ] **Dia 14 — Registrar aprendizados.** Peça "atualize o CLAUDE.md com o que aprendemos esta semana".

## Semana 3 — Conectar e automatizar
- [ ] **Dia 15 — MCP.** Rode `/mcp` para ver servidores. Adicione um (ex.: `claude mcp add --transport stdio playwright -- npx -y @playwright/mcp@latest`) e teste.
- [ ] **Dia 16 — Conectores do dia a dia.** Conecte Google Drive, Gmail, Slack, Notion ou o que sua empresa usa (em claude.ai → Configurações → Conectores; ou via MCP no Claude Code). Peça um resumo de algo que está lá.
- [ ] **Dia 17 — Plugins.** Rode `/plugin`, navegue pelos marketplaces e instale um plugin oficial que faça sentido para você.
- [ ] **Dia 18 — Hooks.** Entenda o hook de proteção do kit (`hooks/proteger_arquivos.py`). Teste pedir para ler um `.env` falso e veja o bloqueio.
- [ ] **Dia 19 — Headless.** Rode `claude -p "resuma o arquivo X em 5 tópicos" --output-format json` no terminal. Isso é a base de qualquer automação.
- [ ] **Dia 20 — Agendamento.** Crie uma tarefa agendada (no app Desktop/web: Scheduled; no CLI: `/schedule`; ou cron chamando `claude -p`) para um relatório semanal.
- [ ] **Dia 21 — Mapear um processo.** Use `/automatizar-processo` só até a Fase 1 com uma rotina real sua.

## Semana 4 — Construir algo que fica
- [ ] **Dia 22–24 — Automação real.** Complete as fases 2 a 4 de `/automatizar-processo` para a rotina escolhida.
- [ ] **Dia 25 — Sua própria skill.** Transforme um procedimento que você repete em uma skill (`~/.claude/skills/<nome>/SKILL.md`). Use a skill `skill-creator` se disponível.
- [ ] **Dia 26 — Seu próprio agent.** Rode `/agents` → criar novo, descreva um especialista que falta no kit.
- [ ] **Dia 27 — Paralelismo.** Rode duas sessões em pastas/worktrees diferentes, ou peça ao Claude para delegar 3 tarefas independentes a subagentes ao mesmo tempo.
- [ ] **Dia 28 — Segurança.** Revise `.claude/settings.json` dos seus projetos: o que deve ser `deny`? Que dados pessoais circulam? Rode o agente `compliance-lgpd` numa pasta.
- [ ] **Dia 29 — Medir.** Compare o tempo de 3 rotinas antes × depois. Registre.
- [ ] **Dia 30 — Ensinar.** Mostre a um colega o seu workflow. Empacote suas skills/agents como plugin para o time (veja o `README.md` do kit).
