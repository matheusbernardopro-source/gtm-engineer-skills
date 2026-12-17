---
name: govern-gtm
description: "Use para definir governança de GTM, responsabilidades, cadência de revisão ou especificar mudança em dados, definições e automações com teste e reversão. Capítulo 9."
---

# Governança de GTM

Siga as [orientações de trabalho](../ask-gtm/references/operacao.md).

## Decida o que precisa ser mantido

Para pedidos de governança, entregue um registro de responsabilidades. Para uma mudança específica, faça a especificação de uma página e o plano de implantação. São adaptações do capítulo 9, fora das oito fichas numeradas.

| Objeto | Evidência a procurar | Responsabilidade a esclarecer |
|---|---|---|
| Definições | Critério vigente de ICP, etapa, qualificação ou métrica | Quem mantém a versão e avalia os impactos de uma alteração |
| Dados | Campos, valores aceitos, relações, fontes oficiais e validações | Quem controla o esquema e verifica os efeitos em sistemas dependentes |
| Mudanças | Pedido, motivo, decisão, versão, testes, resultado e retorno | Quem responde pela mudança e consegue desfazê-la |

Para cada componente peça uma pessoa com poder para decidir, acesso aos sinais de falha e condições de intervir. Um departamento não identifica essa pessoa. Registre pendências sem inventar nomes.

## Prepare a mudança

1. Registre o problema, afetados, motivo para agir agora e resultado esperado. Compare impacto e custo das alternativas. Descreva a dor nas palavras da equipe.
2. Entregue a especificação com seis respostas curtas. Qual é o problema? O que muda? O que permanece igual? Quem é afetado? Como saber se funcionou? Como desfazer?
3. Mapeie campo ou regra anterior, dependências, versão nova e data de vigência. Trace um caso comum, um de exceção e um de fronteira, com resultado esperado, evidência, resultado observado e situação. Marque testes não executados como pendentes. Ao renomear um motivo de perda confira o histórico, a automação e o relatório dependente.
4. Descreva o piloto com a equipe afetada, instrução curta, canal e janela de suporte. O capítulo exemplifica uma alteração em uma equipe por quatro a seis semanas. Ajuste a janela à métrica. Escreva o comunicado em rascunho com o que muda, por quê, para quem e o comportamento esperado.
5. Registre valor anterior, condição de reversão, procedimento para restaurar regra e tratar registros afetados, responsável e conferência posterior. Planeje como observar adoção e efeito. Implantação e envio dependem do escopo autorizado.

## Estabeleça a cadência

Monte agenda com responsável, insumo, pergunta e decisão a registrar. Semanalmente reveja higiene de oportunidades, SLA, erros de preenchimento, enriquecimento e exceções em 15 a 30 minutos como referência. Mensalmente reveja conversões, atribuição, erros dos fluxos e fila de pedidos. Trimestralmente confronte definições e ICP com o pós-venda e escolha o que manter, melhorar ou retirar. Leve o resultado ao [ciclo de melhoria](../improve-gtm/SKILL.md).
