---
name: model-gtm-data
description: "Use para modelar ou auditar dados de GTM no CRM, identidade, deduplicação, campos por etapa, fonte oficial e divergências de relatórios. Capítulo 3."
---

# Modelo de dados de GTM

Siga as [orientações de trabalho](../ask-gtm/references/operacao.md).

## Parta da decisão afetada

Se a primeira negativa do diagnóstico do apêndice F ocorrer na pergunta 2, consulte o capítulo 3. Use a [ficha 02](../define-icp/references/ficha.md) para atributos de segmentação ou a [03](../define-stages/references/ficha.md) para campos de passagem. Se a regra comercial estiver indefinida, deixe a implementação pendente e indique a pergunta que resolve a ambiguidade.

## Produza dois artefatos do capítulo 3

**Mapa de entidades e vínculos.** Para cada objeto, documente chave, origem, relações obrigatórias, conversão, duplicidade e resposta à falha. Comece com esta proposta e valide a realidade da empresa.

| Entidade | Identificação sugerida | Vínculo a testar |
|---|---|---|
| Conta | Domínio validado, com nome normalizado como pista secundária | Uma conta pode ter vários contatos, negócios e usuários |
| Contato | E-mail validado | Conta, papéis nas oportunidades e interações em campanhas |
| Lead | Chave de entrada e regra única de conversão | Preserve origem ao converter em contato. Declare se o objeto é dispensado |
| Oportunidade | ID gerado pelo sistema | Conta obrigatória, contato principal e contrato quando houver |
| Campanha | ID imutável | Contatos e interações com data, mesmo após renomear a campanha |
| Uso, assinatura e atividade | Chaves nativas e referência à conta | Uso por usuário e conta, vigência, renovação, responsável e saúde |

**Matriz de autoridade e validação.** Entregue uma linha por campo crítico ou métrica com objeto, etapa em que é exigido, valores aceitos, fonte oficial, quem pode escrever, destino da sincronização, ação se ausente e responsável. Verifique a divisão típica entre CRM para negócios, marketing para campanhas, faturamento para contratos e receita e base analítica para histórico. Declare qual fonte prevalece no conflito. Separe história de decisão operacional em tempo real. Revise trimestralmente e ao trocar sistemas.

## Teste a integridade

1. Simule cadastro repetido, domínio compartilhado e e-mail ausente. Recomende correspondência determinística quando houver chave confiável. Encaminhe conflito à revisão com trilha de auditoria. Não funda registros por semelhança de nome.
2. Tente reconstruir uma passagem impossível, como avanço sem comprador vinculado. Identifique o campo que deveria bloquear a transição, o prazo de correção e quem recebe o alerta.
3. Confira se a fonte inicial sobrevive a um segundo toque, se as mudanças de data têm histórico e se um registro órfão afeta a atribuição. Compare volumes, completude e distribuição de valores ao longo do tempo.
4. Para a falha prioritária, entregue um controle de estrutura, um de comportamento, uma forma de detectar desvio e um responsável com autoridade. Para a previsão, o caso do capítulo 3 orienta a exigir justificativa na alteração de prazo, destacar a contagem na revisão, acompanhar a frequência de alterações e dar a manutenção a uma pessoa.

Antes de recomendar o fluxo dependente, explicite quais chaves, vínculos, campos, autoridades ou controles ainda não podem ser testados. Use [governança](../govern-gtm/SKILL.md) para mudanças de esquema.
