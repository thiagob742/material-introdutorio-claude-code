---
name: fechamento-mensal
description: Conduz o fechamento contábil-financeiro mensal de uma empresa ou cliente, do recebimento dos arquivos até o pacote de relatórios revisado. Use quando o usuário pedir "fechamento do mês", "fechar competência", "pacote mensal", "close" ou enviar balancete, extratos e relatórios do ERP de um período.
---

# Fechamento mensal assistido

Objetivo: produzir um fechamento **rastreável e revisado**, com o contador responsável aprovando cada ajuste.

## Pré-requisitos
- Pasta do período, por exemplo `clientes/<cliente>/<AAAA-MM>/entrada/`
- CLAUDE.md do cliente com regime tributário, plano de contas e particularidades (use a skill `preparar-projeto` se não existir)

## Etapas

### 1. Checklist de entrada
Liste o que chegou e o que falta, comparando com:
- [ ] Balancete do período e do mês anterior
- [ ] Razão das contas de caixa/bancos, clientes, fornecedores, impostos
- [ ] Extratos bancários (OFX/CSV/PDF) de todas as contas
- [ ] Relatórios de faturamento e notas emitidas/recebidas (XML ou relatório)
- [ ] Folha de pagamento (resumo) e provisões
- [ ] Contratos novos, empréstimos, imobilizado adquirido/baixado

Escreva `<AAAA-MM>/checklist.md` com status. Se faltarem itens críticos, pare e informe.

### 2. Conciliações (delegar ao agente `conciliador`)
Use a skill `conciliacao-bancaria` para cada conta. Gere `saida/conciliacoes/`.

### 3. Análise de saldos e variações (agente `contador-analista`)
- Variação > 20% e > R$ 5.000 (ajuste ao porte) entre meses: explicar
- Contas transitórias e "a classificar" com saldo: listar
- Saldos invertidos: listar
- Provisões (férias, 13º, contingências) atualizadas?

### 4. Tributos do período (agente `especialista-tributario`)
Conferir apurações e guias contra base de cálculo do balancete. Registrar diferenças.

### 5. Ajustes propostos
Tabela única `saida/ajustes_propostos.md`: `# | Débito | Crédito | Valor | Histórico | Fundamento | Evidência | Status (pendente/aprovado)`.
**Nunca lance no ERP sem aprovação explícita do usuário.**

### 6. Revisão independente (agente `controller-auditor`)
Passe todo o pacote para revisão. Corrija achados críticos e altos antes de seguir.

### 7. Pacote de relatórios (agentes `analista-fpa` + `redator-tecnico`)
- DRE gerencial com análise vertical/horizontal
- Fluxo de caixa realizado
- Indicadores principais
- Carta/resumo de 1 página ao cliente ou diretoria

### 8. Registro
Atualize o CLAUDE.md do cliente com aprendizados do mês (novas contas, padrões, pendências recorrentes).

## Saída final
```
<AAAA-MM>/
├── checklist.md
├── saida/conciliacoes/
├── saida/ajustes_propostos.md
├── saida/revisao_auditoria.md
└── saida/relatorio_mensal.md (+ .xlsx/.pdf se solicitado)
```
