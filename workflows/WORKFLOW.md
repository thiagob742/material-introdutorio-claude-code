# Workflow de trabalho com Claude

> Um método único para qualquer área — contabilidade, financeiro, jurídico, software ou automação.
> Sigla para lembrar: **C-E-P-E-V-R** → Contexto, Explorar, Planejar, Executar, Verificar, Registrar.

```mermaid
flowchart LR
  C[1. Contexto<br/>CLAUDE.md + arquivos] --> E[2. Explorar<br/>ler antes de agir]
  E --> P[3. Planejar<br/>Plan Mode / plano escrito]
  P -->|você aprova| X[4. Executar<br/>em passos pequenos]
  X --> V[5. Verificar<br/>testes, recálculo, auditor]
  V -->|achou erro| X
  V --> R[6. Registrar<br/>aprendizados no CLAUDE.md]
  R -.próxima tarefa.-> C
```

## 1. Contexto — "o Claude só sabe o que está na janela"
- Abra o Claude Code **dentro da pasta certa** (`cd pasta-do-cliente && claude`).
- Garanta que existe um `CLAUDE.md` (use a skill `preparar-projeto` ou `/init`).
- Aponte arquivos com `@caminho/arquivo` no prompt em vez de colar conteúdo.
- Diga o **objetivo**, o **público** da entrega e o **formato** esperado.

## 2. Explorar — ler antes de escrever
- Prompt típico: *"Leia os arquivos em `2026-11/entrada/` e me diga o que tem, o que falta e o que parece inconsistente. Não altere nada ainda."*
- Para buscas grandes, o Claude usa subagentes de exploração e devolve só a conclusão.

## 3. Planejar — o passo que mais economiza tempo
- Ative o **Plan Mode** (`Shift+Tab` até aparecer *plan mode*). O Claude investiga e propõe o plano sem alterar arquivos.
- Revise o plano: está faltando algo? A ordem faz sentido? Onde precisa da sua aprovação?
- Para tarefas complexas peça: *"pense com cuidado nas alternativas antes de propor"*.

## 4. Executar — passos pequenos e verificáveis
- Aprove o plano e deixe o Claude executar. Use `acceptEdits` (Shift+Tab) quando confiar no plano.
- Delegue a agentes especializados: *"use o agente conciliador para as 3 contas bancárias"*.
- Tarefas independentes podem rodar em paralelo (vários subagentes ou várias sessões).
- Interrompa a qualquer momento com `Esc`; volte atrás com `Esc Esc` / `/rewind`.

## 5. Verificar — nunca pule
| Área | Como verificar |
|---|---|
| Contábil/financeiro | Recalcular totais com script; prova de conciliação; agente `controller-auditor` |
| Jurídico | Toda citação conferida na fonte; `[VERIFICAR]` em tudo que não foi; revisão do advogado |
| Software | Testes passando (saída visível); agente `revisor-codigo`; rodar o app |
| Automação | `--dry-run` com dados reais; checar logs; idempotência (rodar 2x) |

## 6. Registrar — o Claude fica melhor a cada uso
- Peça: *"adicione ao CLAUDE.md o que aprendemos hoje"* ou use `/memory`.
- Erros recorrentes viram **regras** no CLAUDE.md; procedimentos repetidos viram **skills**; especialidades viram **agents**; verificações obrigatórias viram **hooks**.

---

## Fluxos prontos por área

### Contabilidade — fechamento mensal
`/fechamento-mensal` → checklist de entrada → `conciliador` (bancos) → `contador-analista` (variações, provisões) → `especialista-tributario` (apurações) → ajustes propostos (aprovação humana) → `controller-auditor` → `analista-fpa` + `redator-tecnico` (pacote) → registrar aprendizados.

### Financeiro — projeção de caixa semanal
`/fluxo-caixa-13-semanas` toda segunda-feira (pode ser uma **tarefa agendada**) → atualizar contas a receber/pagar → cenários → alerta se saldo < mínimo → resumo de 1 página para a diretoria.

### Jurídico — revisão de contrato
`/revisao-contratual` → perguntas de contexto → `revisor-contratos` (matriz de riscos + redações) → `compliance-lgpd` (cláusulas de dados) → `pesquisador-juridico` só se houver tese controversa → revisão do advogado → `redator-tecnico` (e-mail ao cliente).

### Software — nova funcionalidade
Plan Mode + `arquiteto-software` → aprovar plano → `engenheiro-testes` escreve testes (TDD) → implementação → testes verdes → `revisor-codigo` → commit/PR.

### Automação — rotina manual vira robô
`/automatizar-processo` → `analista-processos` (AS-IS, ROI) → `arquiteto-software` (desenho) → `engenheiro-automacao` + `engenheiro-testes` → `revisor-codigo` / `compliance-lgpd` → agendamento + README + métrica de sucesso.

---

## Regras de ouro
1. **Você é o responsável.** O Claude prepara; você revisa e assina.
2. **Números vêm de código**, não de "cabeça" do modelo.
3. **Fontes ou nada** em temas jurídicos e tributários.
4. **Originais são sagrados**: trabalhe em cópias.
5. **Contexto limpo**: `/clear` ao trocar de assunto; `/compact` em sessões longas.
6. **Aprovação humana** antes de qualquer ação irreversível (enviar, transmitir, pagar, publicar, commitar em produção).
