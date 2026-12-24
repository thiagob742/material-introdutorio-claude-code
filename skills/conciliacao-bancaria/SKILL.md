---
name: conciliacao-bancaria
description: Concilia extrato bancário com razão contábil ou relatório do ERP usando um script determinístico em camadas (valor+data+documento, tolerância de datas, descrição). Use quando o usuário pedir conciliação bancária, cruzamento de extrato, "bater banco", encontrar diferenças entre banco e contabilidade.
---

# Conciliação bancária

Use o script `scripts/conciliar.py` (só biblioteca padrão do Python 3.9+, sem dependências).

## Passo a passo
1. **Normalize os arquivos** para CSV com colunas `data;descricao;documento;valor`
   - `data` em DD/MM/AAAA ou AAAA-MM-DD
   - `valor` com crédito positivo e débito negativo; aceita `1.234,56` ou `1234.56`
   - Do lado do razão, use o sinal **do ponto de vista do banco** (entrada de dinheiro = positivo)
   - Se o extrato vier em OFX ou PDF, converta primeiro (escreva um pequeno script; para PDF use `pdfplumber`)
2. **Rode o script**:
   ```bash
   python3 scripts/conciliar.py --banco extrato.csv --razao razao.csv --saida saida/ --tolerancia-dias 3
   ```
3. **Leia o resumo** que o script imprime e os arquivos gerados:
   - `conciliados.csv` — pares encontrados e a regra usada (trilha de auditoria)
   - `pendentes_banco.csv` — no extrato, sem correspondência no razão
   - `pendentes_razao.csv` — no razão, sem correspondência no extrato
   - `resumo.md` — totais e diferença
4. **Analise as pendências** e classifique cada uma: tarifa/juros não lançados, em trânsito, duplicidade, erro de valor, estorno, agrupamento (um-para-muitos).
5. Para agrupamentos, rode com `--agrupar` (tenta combinações de até 3 lançamentos que somem o valor).
6. **Proponha ajustes** em tabela (Débito | Crédito | Valor | Histórico) e peça aprovação.

## Teste rápido
```bash
python3 scripts/conciliar.py --banco exemplos/extrato_exemplo.csv --razao exemplos/razao_exemplo.csv --saida saida_teste --agrupar
```

## Regras
- Nunca altere os arquivos de entrada.
- Valores são tratados em centavos inteiros (sem erro de arredondamento).
- Se os saldos de abertura não forem informados, diga que a conciliação é apenas de movimentos.
