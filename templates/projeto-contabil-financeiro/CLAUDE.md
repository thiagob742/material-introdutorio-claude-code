# Cliente: <Razão Social> — memória do projeto
# Copie para a raiz da pasta do cliente. O Claude lê este arquivo automaticamente ao iniciar.

## Contexto
- Atividade: <descrição> · CNAE principal: <código>
- Regime tributário: <Simples Nacional (anexo _) | Lucro Presumido | Lucro Real trimestral/anual>
- Porte e faturamento aproximado: <...>
- ERP / sistema contábil: <Domínio | Alterdata | Omie | TOTVS | SAP | outro>
- Bancos: <banco — conta — finalidade>
- Responsável técnico (aprova ajustes): <nome>
- Contato no cliente: <cargo> (não registrar telefone/e-mail aqui)

## Estrutura de pastas
- `referencias/` — plano de contas, políticas contábeis, contrato social (somente leitura)
- `AAAA-MM/entrada/` — arquivos recebidos do cliente (somente leitura)
- `AAAA-MM/saida/` — tudo o que o Claude gera

## Particularidades contábeis
- <ex.: receita reconhecida na entrega; contratos anuais com faturamento mensal>
- <ex.: conta 1.1.2.05 "Adiantamentos a fornecedores" precisa de abertura por fornecedor>
- Materialidade para investigar variações: > 20% e > R$ <valor>

## Calendário
- Recebimento de documentos até o dia <X>; fechamento até o dia <Y>; entrega do pacote até o dia <Z>.

## Comandos úteis
- Conciliação: `python3 <caminho-do-kit>/skills/conciliacao-bancaria/scripts/conciliar.py --banco ... --razao ... --saida AAAA-MM/saida/conciliacoes --agrupar`

## Regras
- Ajustes são sempre PROPOSTOS em `saida/ajustes_propostos.md`; lançar no ERP só com aprovação.
- Relatórios ao cliente passam pelo agente `controller-auditor` antes.
- Folha: usar apenas totais por evento, nunca valores individuais por colaborador em relatórios.

## Aprendizados (atualize a cada fechamento)
- <AAAA-MM>: <ex.: banco X passou a cobrar tarifa agrupada no dia 5 — conciliar com --agrupar>

@referencias/politicas-contabeis.md
