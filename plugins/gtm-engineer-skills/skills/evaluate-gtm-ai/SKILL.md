---
name: evaluate-gtm-ai
description: "Use para avaliar IA ou automação em GTM, distinguir sugestão de decisão humana e testar se uma recomendação é explicável. Apêndice D."
---

# IA na operação de GTM

Siga as [orientações de trabalho](../ask-gtm/references/operacao.md).

## Defina a fronteira da decisão

Identifique a tarefa repetitiva, qual entrada é observada, qual regra já existe, a pessoa que responde e a consequência de erro. Se faltarem definições ou dados confiáveis, devolva um diagnóstico da dependência e limite a IA à preparação verificável.

| Área | Assistência possível | Decisão reservada à pessoa responsável |
|---|---|---|
| ICP e funil | Comparar retenção por segmento, sugerir critérios | Escolher segmentos, limiares e quais provas permitem avanço |
| Dados | Padronizar valores, apontar duplicatas ou anomalias | Escolher esquema, fonte oficial e campos obrigatórios |
| Inbound e outbound | Resumir contexto, sugerir pontuação justificada, inferir persona e preparar rascunhos | Aprovar regras de prioridade, roteamento, sequência e exceções |
| Pipeline | Sinalizar adiamentos, silêncio, objeções e risco com evidência | Confirmar avanço e assumir compromissos da previsão |
| Atribuição | Resumir padrões de influência | Selecionar o modelo e alocar orçamento |
| Clientes | Detectar mudanças de uso, risco e sinais de expansão | Validar intervenção e proposta ao cliente |
| Governança | Apontar desvios de definição, esquema ou qualidade | Aprovar ou reverter alterações |
| Melhoria | Localizar onde o fluxo se deteriora | Escolher a mudança e julgar o efeito |

## Entregue um parecer operacional

Escolha entre assistência revisável, automação de regra já definida ou correção prévia da base. Registre entrada, evidência verificável, sugestão, limite da inferência, pessoa que valida, como discordar, alternativa manual e métrica de erro ou esforço. Mostre um caso com contexto suficiente e outro com informação ausente ou contraditória.

Por exemplo, ao resumir uma ligação, extraia objeção, frase de apoio, próximo passo combinado e incertezas. Se a data não aparece, marque como desconhecida. Um resumo não autoriza mover a oportunidade. Verifique se o operador consegue explicar a sugestão, corrigi-la e observar o impacto. Para implantação, siga a [especificação de mudança](../govern-gtm/SKILL.md).
