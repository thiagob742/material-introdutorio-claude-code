# Biblioteca de prompts

## A anatomia de um bom prompt

```
<papel>      Quem o Claude deve ser (opcional quando um agent já define isso)
<contexto>   Situação, público, por que isso importa, arquivos (@caminho)
<tarefa>     O que fazer, em verbos claros, com critério de "pronto"
<formato>    Como entregar (tabela, .xlsx, memorando, código + testes)
<restricoes> O que não fazer, limites, quando parar e perguntar
<exemplos>   1 a 3 exemplos do resultado desejado (few-shot), se houver
```

Dicas que fazem diferença:
1. **Explique o porquê.** "Isto vai para o conselho, que lê só a primeira página" muda tudo.
2. **Seja específico no formato.** "Tabela com colunas X, Y, Z" vence "organize os dados".
3. **Use tags XML** para separar instruções de material: `<contrato>...</contrato>`.
4. **Dê exemplos** quando o estilo importa — o Claude imita muito bem.
5. **Peça raciocínio** em problemas difíceis: "analise as alternativas antes de concluir".
6. **Permita a incerteza:** "se não tiver certeza, diga e explique o que precisaria para confirmar".
7. **Divida tarefas grandes** em etapas (planejar → executar → revisar).
8. **Itere.** A primeira resposta é rascunho; responda com correções específicas.

---

## Contabilidade

**Análise de balancete**
```
Use o agente contador-analista.
<contexto>Cliente em Lucro Presumido, serviços de engenharia. Fechamento de 11/2026.
Arquivos: @2026-11/entrada/balancete_nov.xlsx e @2026-10/entrada/balancete_out.xlsx</contexto>
<tarefa>Compare os dois balancetes. Liste: (1) variações acima de 20% e R$ 5.000,
(2) saldos invertidos, (3) contas transitórias com saldo, (4) provisões que parecem desatualizadas.
Use Python para os cálculos.</tarefa>
<formato>Tabela por item com conta, saldo out, saldo nov, variação, hipótese e pergunta ao cliente.
No topo, resumo de 5 linhas.</formato>
<restricoes>Não proponha lançamentos ainda. Não altere os arquivos.</restricoes>
```

**Classificação de lançamentos a partir de extrato**
```
Classifique cada linha de @extrato_nov.csv numa conta do plano @referencias/plano_contas.xlsx.
Para cada linha: conta débito, conta crédito, histórico padrão e confiança (alta/média/baixa).
Itens de confiança baixa vão para uma aba separada "revisar". Gere saida/classificacao_nov.xlsx.
```

## Tributário

**Comparar regimes**
```
Use o agente especialista-tributario.
Empresa de software (SaaS), faturamento previsto de R$ 3,6 milhões em 12 meses, folha de R$ 1,1 milhão/ano,
clientes 100% B2B em SP. Compare Simples Nacional (verifique anexo e fator R), Lucro Presumido e Lucro Real.
Monte uma planilha com as alíquotas em células de premissa. Inclua uma seção sobre como a
transição para CBS/IBS (2026–2033) pode mudar a comparação. Indique a data-base da legislação.
```

## Financeiro

**Análise real × orçado**
```
Use o agente analista-fpa. Com @orcado_2026.xlsx e @realizado_jan_nov_2026.xlsx, monte a bridge de EBITDA
acumulado (orçado → real) explicando as 5 maiores variações. Separe efeito preço, volume e custo quando possível.
Entrega: 1 tabela, 1 gráfico de cascata (PNG) e 3 mensagens para a diretoria.
```

## Jurídico

**Triagem de contrato**
```
/revisao-contratual @documentos/contrato_saas_fornecedor.pdf
Representamos a CONTRATANTE. Valor anual ~R$ 240 mil, prazo de 36 meses. Preocupação principal:
limitação de responsabilidade e o que acontece com nossos dados ao fim do contrato.
```

**Pesquisa com fontes**
```
Use o agente pesquisador-juridico. Questão: quais são os requisitos atuais para que a assinatura eletrônica
avançada seja aceita em contratos entre empresas privadas no Brasil? Use apenas fontes oficiais,
cite artigo e link com data de acesso. Marque [VERIFICAR] tudo o que não confirmar.
```

## Software

**Feature com plano**
```
(em Plan Mode) Quero um endpoint que receba XMLs de NF-e, valide o schema, extraia emitente, destinatário,
itens e impostos e grave no Postgres. Explore o projeto, use o agente arquiteto-software para propor
a abordagem e me mostre o plano com os testes que serão escritos primeiro.
```

**Revisão antes do commit**
```
Use o agente revisor-codigo no diff atual. Foque em cálculo monetário, tratamento de erro e dados pessoais em log.
```

## Automação

**Descobrir o que automatizar**
```
/automatizar-processo
Toda segunda-feira eu baixo os extratos de 4 bancos, colo numa planilha, cruzo com o contas a receber
do ERP e mando um e-mail para o comercial com os clientes que pagaram. Leva umas 3 horas.
```

**Claude em modo headless (para scripts e agendamentos)**
```bash
claude -p "Leia os PDFs em ./entrada, extraia número, data, CNPJ e valor de cada nota e responda só JSON" \
  --output-format json > notas.json
```

---

## Prompts de "meta-trabalho" (fazem o Claude melhorar seu próprio uso)
- "Antes de começar, me faça as perguntas que você precisa para fazer isso muito bem."
- "Revise sua própria resposta como um auditor cético e liste o que pode estar errado."
- "O que deveríamos adicionar ao CLAUDE.md para você não errar isso de novo?"
- "Transforme o que fizemos agora em uma skill reutilizável."
- "Quais partes desta tarefa poderiam rodar em paralelo com subagentes?"
