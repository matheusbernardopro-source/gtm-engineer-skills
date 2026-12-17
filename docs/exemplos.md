# Exemplos de GTM para copiar no Codex

[Instalação e catálogo](../README.md) · [Cenários de aceitação](validacao.md)

Todos os dados abaixo são fictícios. Cada pedido funciona de forma independente. Substitua os números e as regras pelos seus quando for trabalhar com dados reais.

## 1. Descobrir qual ficha abrir

```text
$gtm-engineer-skills:ask-gtm
Já temos acordo sobre o ICP, o ciclo de vida e as etapas de venda.
Cada objeto do CRM tem identificador, fonte oficial e campos exigidos.
O inbound é acompanhado, mas não sabemos quais contas de prospecção
viram reunião. Qual ficha devo usar e qual dado devo conferir primeiro?
```

**Como avaliar a resposta** — A primeira lacuna confirmada é a demanda gerada por prospecção. A [ficha 05](../plugins/gtm-engineer-skills/skills/design-outbound/references/ficha.md) permite conferir quantas contas distintas foram abordadas por grupo, quais responderam e quais chegaram a uma reunião. Sem a base de abordagens, a taxa fica indisponível.

## 2. Revisar o pipeline sem inflar a previsão

```text
$gtm-engineer-skills:review-pipeline
Use os critérios didáticos da ficha 06. Analise duas oportunidades
únicas da mesma moeda, com conta, comprador, dor e responsável confirmados.

A — R$ 40 mil, compromisso confirmado pelo comprador, data dentro
do trimestre, nenhum adiamento ou alerta, assinatura combinada para dia 18.
B — R$ 30 mil, três adiamentos e nenhuma próxima ação confirmada.

Separe o valor bruto da previsão firme. Não edite registros.
```

| Medida | Resultado esperado | Motivo |
|---|---|---|
| Valor bruto | R$ 70 mil | Soma dos dois registros |
| Previsão firme | R$ 40 mil | A tem compromisso, evidência e próxima ação |
| Em revisão | R$ 30 mil | B precisa de nova evidência do comprador |

O [modelo da ficha 06](../plugins/gtm-engineer-skills/skills/review-pipeline/references/ficha.md) é uma referência didática. Confirme as regras locais antes de usá-las no CRM.

## 3. Calcular a retenção líquida de receita

```text
$gtm-engineer-skills:manage-expansion
No início do período havia R$ 100 mil de receita recorrente.
Na mesma carteira houve R$ 25 mil de expansão, R$ 5 mil de redução
e R$ 10 mil de cancelamentos. Novos clientes trouxeram R$ 50 mil.
Calcule a NRR, mostre a conta e explique quais valores entraram.
```

**Resultado esperado** — A carteira inicial terminou com R$ 110 mil. A NRR é de 110%, calculada por `(100 + 25 − 5 − 10) / 100`. As vendas a clientes novos ficam fora da conta.

## 4. Verificar os números no terminal

Com Python 3.10 ou superior e uma cópia local do repositório, execute a partir da raiz.

```sh
python -B plugins/gtm-engineer-skills/skills/ask-gtm/scripts/gtm.py diagnostico S S N
python -B plugins/gtm-engineer-skills/skills/ask-gtm/scripts/gtm.py taxa 3 20
python -B plugins/gtm-engineer-skills/skills/ask-gtm/scripts/gtm.py nrr 100 25 5 10
```

A primeira chamada identifica demanda, que corresponde às fichas 04 e 05. O contexto da conversa permite escolher entre inbound e outbound. As outras chamadas retornam 15,00% de conversão e 110,00% de NRR.
