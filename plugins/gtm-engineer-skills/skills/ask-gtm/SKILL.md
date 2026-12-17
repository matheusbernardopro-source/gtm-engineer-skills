---
name: ask-gtm
description: "Entrada de gtm-engineer-skills. Use para escolher uma ficha, diagnosticar um gargalo de GTM, entender as skills ou decidir por onde começar em engenharia de receita."
---

# Por onde começar em GTM

Responda em português do Brasil. Para diagnóstico geral use a ordem do apêndice F de *The GTM Engineering Playbook*, de Nirmal Shah. Para uma ficha pedida pelo nome ou número, abra diretamente a especialidade correspondente.

## Primeiro, entenda a intenção

1. Se pedirem ajuda sobre o plugin, mostre como chamar uma skill por nome, por exemplo `$gtm-engineer-skills:map-gtm`, e ofereça a parte relevante do catálogo. Não comece um diagnóstico ou exercício sem esse pedido.
2. Se houver uma tarefa definida, leia o SKILL.md indicado abaixo e siga suas instruções nesta conversa. Execute a tarefa no escopo solicitado. Se a pessoa só quer uma indicação, dê o nome, o porquê e o que levar.
3. Em um diagnóstico aberto, siga a sequência abaixo. Reutilize respostas anteriores. Quando souber a rota, explique em uma frase qual evidência a determinou e comece pela especialidade correspondente. Em caso de ambiguidade entre duas fichas, peça o dado que as distingue. Trabalhe em uma de cada vez.

## Diagnóstico do apêndice F

Faça uma pergunta por vez. Marque sim quando houver confirmação, não quando houver negativa ou contradição demonstrada e ? se faltar informação. Pare na primeira negativa. Se encontrar ? antes dela, faça a pergunta em aberto e proponha a verificação indicada. Cinco respostas afirmativas levam a govern-gtm e depois improve-gtm.

| Nº | Pergunta | Verificação | Ponto de partida se a resposta for negativa |
|---|---|---|---|
| 1 | Marketing, vendas e pós-venda concordam sobre o cliente ideal, o ciclo de vida e as etapas da negociação? | Peça a cada área que classifique a mesma conta sem consultar as demais. | Caps. 1 e 2 · 01 Mapa. Comece pelo mapa e localize a definição em disputa. |
| 2 | Cada tipo de registro tem campos obrigatórios, fonte oficial e regra para identificar duplicatas? | Confira a chave de uma conta, um contato e uma oportunidade no CRM. | Cap. 3 · 02 ICP e 03 Etapas. Use o modelo de dados para materializar os critérios das fichas 02 ou 03. |
| 3 | Vendas aceita e atende os leads de entrada e de prospecção? A equipe explica as conversões? | Confira origem, aceite, prazo e motivo de recusa em cada frente. | Caps. 4 e 5 · 04 Inbound e 05 Outbound. Escolha 04 para demanda recebida ou 05 para prospecção. Se ambas falham sem diferença de impacto, comece pelo inbound. |
| 4 | As etapas e datas das oportunidades sustentam uma previsão que a direção pode usar? | Peça prova do avanço e justificativa para os adiamentos recentes. | Caps. 6 e 7 · 06 Previsão e 07 Atribuição. Use 06 para confiança na carteira. Escolha 07 para a pergunta de investimento depois de validar a carteira. |
| 5 | A equipe conhece o tempo até o primeiro valor, a distribuição da saúde das contas e a retenção líquida de receita? | Confira marcos de ativação, contas em risco e receita da mesma carteira. | Cap. 8 · 08 Clientes. Use 08 e identifique a primeira lacuna de pós-venda. |

Com respostas compactas, aceite S, N ou ?. Por exemplo, S S N N S aponta para demanda, ainda que a previsão também seja frágil. Em S ? N, confirme os dados antes de escolher a ficha. Consulte [as regras de trabalho e cálculo](references/operacao.md) para validar a rota localmente.

## Catálogo

| Ficha ou fonte | Skill | Quando usar |
|---|---|---|
| 01 | [map-gtm](../map-gtm/SKILL.md) | Desenhe o sistema atual e localize uma falha. |
| 02 | [define-icp](../define-icp/SKILL.md) | Defina o ICP por perfil, estrutura e momento. |
| 03 | [define-stages](../define-stages/SKILL.md) | Separe ciclo de vida e avanço de cada venda. |
| 04 | [design-inbound](../design-inbound/SKILL.md) | Verifique da captura à primeira conversa útil. |
| 05 | [design-outbound](../design-outbound/SKILL.md) | Priorize contas e teste sequências por grupo. |
| 06 | [review-pipeline](../review-pipeline/SKILL.md) | Avalie evidências, riscos e previsão do período. |
| 07 | [plan-attribution](../plan-attribution/SKILL.md) | Selecione a análise adequada à decisão de investimento. |
| 08 | [manage-expansion](../manage-expansion/SKILL.md) | Acompanhe ativação, saúde, expansão e renovação. |
| Cap. 3 | [model-gtm-data](../model-gtm-data/SKILL.md) | Defina chaves, vínculos, campos e fontes oficiais. |
| Cap. 9 | [govern-gtm](../govern-gtm/SKILL.md) | Documente uma mudança, seu teste e a reversão. |
| Cap. 10 | [improve-gtm](../improve-gtm/SKILL.md) | Teste uma mudança no gargalo de maior impacto. |
| Ap. D | [evaluate-gtm-ai](../evaluate-gtm-ai/SKILL.md) | Delimite o uso de IA e a responsabilidade humana. |
| Ap. E | [audit-gtm-stack](../audit-gtm-stack/SKILL.md) | Localize a responsabilidade de cada ferramenta. |
| Ap. B | [gtm-glossary](../gtm-glossary/SKILL.md) | Alinhe termos e critérios com exemplos observáveis. |

## Dependências do apêndice C

ICP, etapas e modelo de dados sustentam inbound e outbound. Essas frentes alimentam pipeline e atribuição. A venda ganha inicia a operação de clientes, que devolve sinais ao ICP e à prospecção. Governança e melhoria atravessam o conjunto. Se uma dependência estiver ausente em uma tarefa específica, entregue a parte sustentada e diga qual conclusão ainda não é possível. Quando a restrição mudar, retome pelo mapa atual.
