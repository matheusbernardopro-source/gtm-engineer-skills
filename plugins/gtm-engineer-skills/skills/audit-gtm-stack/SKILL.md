---
name: audit-gtm-stack
description: "Use para auditar o conjunto de ferramentas de GTM, localizar falhas de integração e atribuir responsabilidades entre sistemas. Apêndice E."
---

# Sistemas de GTM

Siga as [orientações de trabalho](../ask-gtm/references/operacao.md).

## Localize a função que falhou

Abra a [matriz das onze categorias](references/sistemas.md). Se o pedido for sobre um problema específico, comece pelo resultado ausente ou divergente e siga um registro de origem a destino. Se for inventário completo, cubra as onze funções, inclusive quando várias vivem na mesma ferramenta. Distinga função não aplicável, desconhecida e falha comprovada.

1. Nomeie a decisão que depende do sistema e qual fonte deveria prevalecer. Liste categoria, ferramenta real, pessoa responsável, informação lida e escrita, chave de ligação, momento da atualização e destino.
2. Peça evidência em vez de inferir que ter uma licença garante execução. Confira, por exemplo, se a sequência grava o desfecho no CRM e se a equipe de CS vê a gravidade dos chamados na saúde da conta.
3. Compare a evidência com o comportamento esperado e indique onde surgem omissão, conflito, atraso, duplicidade ou dependência manual. Mostre a primeira divergência e seu impacto nas decisões seguintes.
4. Para uma proposta de compra, documente o requisito operacional que ficou descoberto e o teste que demonstraria a capacidade necessária. O índice ajuda a localizar responsabilidades e não ranqueia fornecedores.

## Entrega

Produza uma matriz com as colunas acima e uma recomendação prioritária de ajuste de regra, vínculo, monitoramento ou manutenção. Inclua como testar e como perceber a próxima falha. Como exemplo, se o relatório histórico é coerente e a distribuição leva horas, confira se o fluxo espera a atualização da base analítica. Aponte a [fonte operacional](../model-gtm-data/SKILL.md) apropriada e encaminhe a alteração para [governança](../govern-gtm/SKILL.md).
