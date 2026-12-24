---
name: revisao-contratual
description: Revisão estruturada de contratos sob o direito brasileiro com matriz de riscos, lacunas e redações alternativas. Use quando o usuário enviar um contrato (PDF, DOCX, TXT) e pedir revisão, análise de riscos, "posso assinar?", comparação de versões ou pontos de negociação.
---

# Revisão contratual

Delegue a análise ao agente `revisor-contratos`. Se houver tratamento de dados pessoais relevante, peça também uma revisão do agente `compliance-lgpd` sobre as cláusulas de dados.

## 1. Perguntas obrigatórias (se o usuário não informou)
1. Representamos qual parte? (contratante / contratada / ambos em minuta neutra)
2. Qual o valor aproximado e o prazo?
3. Há algum ponto que preocupa especialmente ou alguma condição comercial já acordada?
4. Nível de profundidade: triagem rápida (15 min) ou revisão completa?

## 2. Leitura
- PDF: extraia o texto (`pdftotext` ou `pdfplumber`); DOCX: `python-docx` ou `pandoc`.
- Numere as cláusulas como no original para referência.

## 3. Checklist
Use `checklist.md` desta skill. Marque cada item como: presente e adequado / presente com risco / ausente / não aplicável.

## 4. Entregável (`<nome>_revisao.md`)
1. **Parecer executivo** (até 6 linhas): recomendação — assinar / assinar com ajustes / não assinar.
2. **Matriz de riscos**: `Cláusula | Tema | Risco | Nível (Alto/Médio/Baixo) | Recomendação`
3. **Redações alternativas**: texto pronto, com versão ideal e versão de concessão.
4. **Lacunas**: cláusulas ausentes recomendadas.
5. **Pontos de negociação** em ordem de prioridade.
6. **Ressalvas**: data da análise, documentos considerados, itens não verificados.

## 5. Comparação de versões (quando houver 2 arquivos)
Gere um diff do texto (`diff` ou `difflib`), ignore mudanças de formatação e produza tabela: `Cláusula | Versão A | Versão B | Impacto para nosso lado`.

## Regras
- Não cite jurisprudência que não foi verificada nesta sessão.
- O original nunca é alterado.
- Este material é apoio técnico; a decisão é do advogado responsável.
