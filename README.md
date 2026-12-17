# GTM Engineer Skills para Codex

**15 skills em português para engenharia de go-to-market (GTM) e operações de receita (RevOps).** Investigue por que os leads não avançam, revise a previsão de vendas e acompanhe a retenção de clientes com base nos dados da sua operação.

[Instalar](#instalação) · [Ver exemplos](docs/exemplos.md) · [Explorar as 15 skills](#catálogo) · [English guide](README.en.md)

## Que decisão você precisa tomar?

| Situação | Comece por | O que você recebe |
|---|---|---|
| Marketing gera leads, mas vendas recusa muitos deles | [Qualificação](plugins/gtm-engineer-skills/skills/define-stages/SKILL.md) | Critérios de MQL e SQL com as evidências para cada passagem |
| O CRM mostra bom tempo de resposta e as reuniões estão caindo | [Inbound](plugins/gtm-engineer-skills/skills/design-inbound/SKILL.md) | Tempos separados de espera, distribuição e contato útil |
| Há muitas contas na lista de prospecção | [Outbound](plugins/gtm-engineer-skills/skills/design-outbound/SKILL.md) | Grupos A, B e C, motivos de prioridade e abordagens por perfil |
| A previsão muda toda semana | [Pipeline e forecast](plugins/gtm-engineer-skills/skills/review-pipeline/SKILL.md) | Negócios por categoria, riscos e perguntas para a revisão |
| A receita cresceu e você quer saber quanto veio da carteira inicial | [Retenção e expansão](plugins/gtm-engineer-skills/skills/manage-expansion/SKILL.md) | Retenção líquida de receita (NRR) e sinais de risco por conta |

## Instalação

Use o Codex CLI com suporte a plugins e o Git instalado. Execute no terminal.

```sh
codex plugin marketplace add matheusbernardopro-source/gtm-engineer-skills
codex plugin add gtm-engineer-skills@gtm-engineer
```

Abra uma nova conversa e selecione `@gtm-engineer-skills` ou chame uma skill pelo nome completo. Se o aplicativo ainda mostrar o catálogo anterior, reabra-o. Para conferir a instalação, rode `codex plugin list -m gtm-engineer --json`.

<details>
<summary>Instalação a partir de uma cópia local</summary>

```sh
git clone https://github.com/matheusbernardopro-source/gtm-engineer-skills.git
cd gtm-engineer-skills
codex plugin marketplace add .
codex plugin add gtm-engineer-skills@gtm-engineer
```

Escolha um método de instalação. Se optar pela cópia local, mantenha a pasta no mesmo caminho.

</details>

## Primeiro uso

Se você ainda está localizando o problema, cole este pedido no Codex.

```text
$gtm-engineer-skills:ask-gtm
Faça o diagnóstico de GTM, uma pergunta por vez.
Na primeira lacuna confirmada, indique a ficha e qual evidência devo buscar.
```

Para testar com dados fictícios, vá direto a uma especialidade.

```text
$gtm-engineer-skills:design-inbound
Um pedido de demonstração entrou às 9h, foi atribuído às 9h04 e
recebeu a primeira resposta útil às 12h46 do mesmo dia.
Onde está a demora? Que dado falta para avaliar o SLA?
```

**Resultado esperado** — A distribuição levou 4 minutos. A espera depois da distribuição foi de 3h42, com 3h46 no total. Para avaliar o cumprimento do prazo, ainda é preciso conhecer a prioridade, o limite e a regra de contagem do SLA.

[Veja mais exemplos com dados sintéticos e respostas esperadas](docs/exemplos.md).

## Catálogo

Para chamar qualquer especialidade, use `$gtm-engineer-skills:` seguido do nome da skill. Os números das fichas e as referências de capítulos acompanham o livro citado em [Método](#método).

| Ficha ou fonte | Instruções | Entrega |
|---|---|---|
| Ap. F | [ask-gtm](plugins/gtm-engineer-skills/skills/ask-gtm/SKILL.md) | Descoberta das skills e diagnóstico ordenado |
| 01 | [map-gtm](plugins/gtm-engineer-skills/skills/map-gtm/SKILL.md) | Desenhe o sistema atual e localize uma falha. |
| 02 | [define-icp](plugins/gtm-engineer-skills/skills/define-icp/SKILL.md) | Defina o ICP por perfil, estrutura e momento. |
| 03 | [define-stages](plugins/gtm-engineer-skills/skills/define-stages/SKILL.md) | Separe ciclo de vida e avanço de cada venda. |
| 04 | [design-inbound](plugins/gtm-engineer-skills/skills/design-inbound/SKILL.md) | Verifique da captura à primeira conversa útil. |
| 05 | [design-outbound](plugins/gtm-engineer-skills/skills/design-outbound/SKILL.md) | Priorize contas e teste sequências por grupo. |
| 06 | [review-pipeline](plugins/gtm-engineer-skills/skills/review-pipeline/SKILL.md) | Avalie evidências, riscos e previsão do período. |
| 07 | [plan-attribution](plugins/gtm-engineer-skills/skills/plan-attribution/SKILL.md) | Selecione a análise adequada à decisão de investimento. |
| 08 | [manage-expansion](plugins/gtm-engineer-skills/skills/manage-expansion/SKILL.md) | Acompanhe ativação, saúde, expansão e renovação. |
| Cap. 3 | [model-gtm-data](plugins/gtm-engineer-skills/skills/model-gtm-data/SKILL.md) | Defina chaves, vínculos, campos e fontes oficiais. |
| Cap. 9 | [govern-gtm](plugins/gtm-engineer-skills/skills/govern-gtm/SKILL.md) | Documente uma mudança, seu teste e a reversão. |
| Cap. 10 | [improve-gtm](plugins/gtm-engineer-skills/skills/improve-gtm/SKILL.md) | Teste uma mudança no gargalo de maior impacto. |
| Ap. D | [evaluate-gtm-ai](plugins/gtm-engineer-skills/skills/evaluate-gtm-ai/SKILL.md) | Delimite o uso de IA e a responsabilidade humana. |
| Ap. E | [audit-gtm-stack](plugins/gtm-engineer-skills/skills/audit-gtm-stack/SKILL.md) | Localize a responsabilidade de cada ferramenta. |
| Ap. B | [gtm-glossary](plugins/gtm-engineer-skills/skills/gtm-glossary/SKILL.md) | Alinhe termos e critérios com exemplos observáveis. |

## Como usar os dados da sua equipe

O plugin traz **oito fichas de trabalho com 77 campos**, um [glossário de GTM](plugins/gtm-engineer-skills/skills/ask-gtm/references/glossario.md) e uma [matriz com 11 categorias de sistemas](plugins/gtm-engineer-skills/skills/audit-gtm-stack/references/sistemas.md). Os exemplos são didáticos. Use os critérios acordados pela sua equipe para decisões reais.

Você pode começar com uma descrição do processo ou dados agregados. Para revisar uma planilha, indique arquivo, aba e se deseja apenas leitura ou edição. O pacote não configura integrações. O acesso a arquivos e sistemas depende das ferramentas autorizadas na sua sessão. Evite incluir dados pessoais ou comerciais em issues públicas.

## Método

Adaptação independente de [*The GTM Engineering Playbook*, de Nirmal Shah](https://www.amazon.com.br/dp/B0GWSR5R7Y). O diagnóstico percorre definições, dados, demanda, previsão e pós-venda. Uma resposta desconhecida pede esclarecimento. A primeira negativa identifica o ponto de partida. Quando as cinco respostas são positivas, o próximo passo é revisar governança e melhoria contínua.

## Verificação

O diagnóstico por conversa e as fichas funcionam sem Python. O [calculador opcional](plugins/gtm-engineer-skills/skills/ask-gtm/references/operacao.md) e os testes usam Python 3.10 ou superior com a biblioteca padrão. Na raiz do repositório, execute `python -m unittest discover -s tests -v`. Veja também os [cenários de aceitação](docs/validacao.md).
