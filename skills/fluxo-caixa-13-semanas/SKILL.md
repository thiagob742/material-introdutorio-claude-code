---
name: fluxo-caixa-13-semanas
description: Monta um fluxo de caixa direto projetado de 13 semanas com cenários, a partir de contas a receber, contas a pagar, folha, impostos e saldo bancário. Use quando o usuário pedir projeção de caixa, "vai faltar dinheiro?", planejamento de tesouraria ou cash forecast.
---

# Fluxo de caixa de 13 semanas

Delegue a modelagem ao agente `analista-fpa`. Ao final, peça ao `controller-auditor` que revise as fórmulas.

## Entradas (peça o que faltar)
- Saldo bancário inicial por conta (data-base)
- Contas a receber em aberto (vencimento, valor, cliente) + histórico de inadimplência/atraso médio
- Contas a pagar em aberto (vencimento, valor, fornecedor)
- Folha: datas e valores (salários, adiantamento, FGTS, INSS, IRRF, benefícios)
- Impostos: calendário de vencimentos e estimativas
- Recorrentes: aluguel, sistemas, empréstimos (parcelas)
- Vendas previstas que ainda não viraram títulos (premissa explícita)

## Modelo
1. Crie `fluxo_caixa_13s.xlsx` (com `openpyxl`) ou CSV + script Python com abas:
   - **Premissas**: data-base, % de atraso de recebimento, % de inadimplência, crescimento, saldo mínimo de segurança
   - **Recebimentos** e **Pagamentos** por semana (semana começa na segunda-feira)
   - **Fluxo**: saldo inicial → entradas → saídas → saldo final por semana
   - **Cenários**: base, pessimista (recebimentos −15% e atraso +7 dias), otimista
2. Fórmulas devem referenciar a aba Premissas (nada de número fixo dentro de fórmula).
3. Destaque semanas em que o saldo fica abaixo do mínimo de segurança.

## Resumo para decisão (1 página)
- Menor saldo projetado, em qual semana, em cada cenário
- Principais alavancas: antecipar recebíveis, renegociar prazos, postergar investimentos, linha de crédito
- Premissas mais sensíveis (o que mais move o resultado)

Formato BR: R$ 1.234,56 e datas DD/MM/AAAA.
