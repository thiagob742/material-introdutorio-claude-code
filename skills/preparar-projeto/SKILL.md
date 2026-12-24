---
name: preparar-projeto
description: Prepara uma pasta de trabalho (cliente, caso jurídico, projeto de software ou automação) para o Claude Code — cria estrutura de pastas, CLAUDE.md com contexto e regras, permissões em .claude/settings.json e .gitignore. Use quando o usuário iniciar um novo cliente, caso ou projeto, ou disser "configura essa pasta", "prepara o projeto".
---

# Preparar projeto para trabalhar com Claude

## 1. Pergunte (em uma única mensagem)
1. Tipo: contábil/financeiro, jurídico, software, automação ou misto?
2. Nome do cliente/projeto e objetivo principal
3. Informações fixas importantes (ex.: regime tributário, ERP usado, área do direito, stack de tecnologia)
4. Há dados sensíveis? (dados pessoais, sigilo profissional, dados bancários)

## 2. Estrutura sugerida
**Contábil/financeiro**
```
<cliente>/
├── CLAUDE.md
├── referencias/      (plano de contas, políticas, contratos sociais)
└── AAAA-MM/entrada/  e  AAAA-MM/saida/
```
**Jurídico**
```
<caso>/
├── CLAUDE.md
├── documentos/   (peças, contratos, provas — somente leitura)
├── pesquisa/
└── minutas/
```
**Software/automação**: siga a convenção da linguagem; inclua `README.md`, `tests/`, `.env.example`.

## 3. CLAUDE.md
Parta do template correspondente na pasta `templates/` do kit (se acessível) ou crie com estas seções:
- **Contexto** (quem é o cliente/projeto, objetivo)
- **Fatos fixos** (regime, sistemas, partes, stack)
- **Como trabalhar aqui** (pastas, nomenclatura de arquivos, formatos de saída)
- **Comandos** (como rodar scripts/testes)
- **Regras** (o que nunca fazer; o que exige aprovação)
- **Aprendizados** (seção que cresce com o tempo)

Mantenha o CLAUDE.md enxuto (idealmente < 150 linhas). Detalhes longos vão em arquivos separados referenciados com `@referencias/arquivo.md`.

## 4. Permissões (`.claude/settings.json`)
Crie com permissões conservadoras: negar leitura de `.env` e pastas de segredos; pedir confirmação para comandos que apagam ou enviam dados. Use o template `templates/*/settings.json` do kit como base.

## 5. Proteções
- `.gitignore` com `.env`, `saida/`, `*.xlsx` de clientes quando o projeto for versionado
- Pasta de documentos originais tratada como somente leitura (declare no CLAUDE.md)

Ao final, mostre a árvore criada e o conteúdo do CLAUDE.md para o usuário ajustar.
