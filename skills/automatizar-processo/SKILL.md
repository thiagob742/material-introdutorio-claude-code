---
name: automatizar-processo
description: Leva uma rotina manual da descoberta até uma automação funcionando — mapeamento AS-IS, desenho TO-BE com revisão humana, business case, implementação, testes e agendamento. Use quando o usuário disser "quero automatizar...", "toda semana eu faço...", "isso é muito manual" ou pedir um robô, script ou integração.
---

# Do processo manual à automação

Esta skill orquestra quatro agentes em sequência. Mostre ao usuário o resultado de cada fase e peça confirmação antes de seguir para a próxima.

## Fase 1 — Descoberta (agente `analista-processos`)
- Entrevista curta (gatilho, entradas, passos, decisões, saídas, dores, volume, tempo)
- Mapa AS-IS em Mermaid e classificação de cada etapa
- Business case com horas economizadas e payback
**Portão**: o usuário escolhe qual parte automatizar primeiro (comece pequeno).

## Fase 2 — Desenho (agente `arquiteto-software`)
- Opções: script local agendado / Claude headless (`claude -p`) / tarefa agendada do Claude Code / n8n-Make-Power Automate / integração via API ou MCP
- Recomendação, riscos, credenciais necessárias, onde roda, quem mantém
- Plano em passos verificáveis
**Portão**: aprovação do plano (use o Plan Mode se estiver no Claude Code).

## Fase 3 — Construção (agentes `engenheiro-automacao` + `engenheiro-testes`)
- Implementar com `--dry-run`, logs, idempotência, `.env.example`
- Testes para as regras de negócio
- Rodar com dados de exemplo e mostrar a saída real

## Fase 4 — Revisão (agentes `revisor-codigo` e, se houver dados pessoais, `compliance-lgpd`)
Corrigir achados bloqueantes.

## Fase 5 — Operação
- Agendar (cron, Agendador de Tarefas do Windows, GitHub Actions ou tarefa agendada do Claude)
- README: como rodar, como pausar, como reverter, quem é notificado em caso de falha
- Atualizar o CLAUDE.md do projeto com o novo comando e a rotina
- Registrar métrica de sucesso (tempo antes × depois) para revisar em 30 dias
