---
name: improve-gtm
description: "Use para priorizar um gargalo de GTM, propor a menor mudança, acompanhar um experimento, avaliar efeitos colaterais e decidir manter, ajustar ou reverter. Capítulo 10."
---

# Melhoria contínua

Siga as [orientações de trabalho](../ask-gtm/references/operacao.md).

## Selecione uma restrição

Consulte o [mapa](../map-gtm/SKILL.md) ou o histórico da última mudança. Se a pessoa ainda não localizou a camada com problema, aplique o [diagnóstico](../ask-gtm/SKILL.md). Não repita um diagnóstico já respondido.

Compare conversão, espera, perdas por etapa, taxa de ganho, ciclo, ativação, expansão ou renovação com uma referência comparável da própria operação. Localize onde a perda de fluxo limita o resultado final. A etapa de menor taxa isolada pode ter pouco impacto. Escolha uma restrição sustentada por evidência e registre a razão de deixar as outras para depois.

## Investigue antes de intervir

Confronte os números com a experiência do operador e com registros individuais. Distinga definição, qualidade de dados, processo, habilidade e volume. Para queda de MQL em SQL, por exemplo, confira motivos de rejeição, versão da pontuação, falhas de enriquecimento e composição das origens. Escreva uma hipótese rival e o que permitiria descartá-la. Use resultados para investigar o sistema, sem atribuir uma taxa agregada ao desempenho de uma pessoa.

## Entregue um registro do ciclo

| Campo | Preenchimento |
|---|---|
| Restrição e evidência | Onde ocorre, quem afeta e medida inicial com período e base |
| Hipótese | Por que ocorre e qual observação a enfraqueceria |
| Intervenção | Uma alteração explicável em um parágrafo e o que ficará constante |
| Medição | Indicador antecedente, resultado posterior e indicador vizinho que poderia piorar |
| Execução | Pessoa responsável, grupo de teste, critério de sucesso e plano de reversão |
| Observação | Janela definida antes do teste, valores depois e fatores que prejudicam a comparação |
| Decisão | Manter, ajustar ou reverter, com justificativa, aprendizado e próxima restrição |

Se faltarem resultados ou a janela estiver aberta, deixe a decisão pendente. A espera pode ser de dias para resposta inbound, semanas para avanço de etapa ou um trimestre para retenção. Registre diferenças absolutas e relativas com denominadores. Confira efeitos adversos antes de concluir. O aumento de conversão após uma regra de MQL mais exigente precisa ser lido junto do volume de SQLs e do esforço de vendas.

Use [governança](../govern-gtm/SKILL.md) para preparar a mudança. Trimestralmente proponha candidatos à retirada, como fluxos sem monitoramento, relatórios sem uso, campos sem aplicação e sequências sem resposta. Confira dependências e reversão. Só justifique reconstrução ampla com evidência de falha estrutural. Atualize o mapa quando o ciclo terminar.
