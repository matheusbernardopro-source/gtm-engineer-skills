# GTM Engineer Skills for Codex

[Português do Brasil](README.md) · [Examples in Portuguese](docs/exemplos.md) · [Skill catalog](README.md#catálogo)

A Codex plugin with **15 agent skills for go-to-market engineering and revenue operations (RevOps)**. It helps B2B teams investigate lead routing, design outbound account tiers, review sales pipeline and forecast risk, and measure customer retention. **The skills, worksheets and default responses are in Brazilian Portuguese.**

## Install

Use Git and a version of the Codex CLI that supports plugins.

```sh
codex plugin marketplace add matheusbernardopro-source/gtm-engineer-skills
codex plugin add gtm-engineer-skills@gtm-engineer
```

Open a new conversation. Check the installed plugin with `codex plugin list -m gtm-engineer --json`. Start with this prompt to get a guided diagnosis in Portuguese.

```text
$gtm-engineer-skills:ask-gtm
Faça uma pergunta por vez e identifique qual parte do nosso GTM investigar primeiro.
```

## Choose a workflow

| Task | Skill | Output |
|---|---|---|
| Find a bottleneck | [ask-gtm](plugins/gtm-engineer-skills/skills/ask-gtm/SKILL.md) | Five ordered questions that stop at the first confirmed gap |
| Define an ideal customer profile | [define-icp](plugins/gtm-engineer-skills/skills/define-icp/SKILL.md) | Company attributes, buying structure and timing signals |
| Align marketing and sales | [define-stages](plugins/gtm-engineer-skills/skills/define-stages/SKILL.md) | Lifecycle and deal stages with evidence requirements |
| Investigate slow inbound response | [design-inbound](plugins/gtm-engineer-skills/skills/design-inbound/SKILL.md) | Routing delay, time to meaningful contact and SLA exceptions |
| Focus outbound sales | [design-outbound](plugins/gtm-engineer-skills/skills/design-outbound/SKILL.md) | Account tiers, buyer roles, sequence hypotheses and outcomes |
| Assess forecast quality | [review-pipeline](plugins/gtm-engineer-skills/skills/review-pipeline/SKILL.md) | Deal evidence, close date changes and risks by forecast category |
| Evaluate marketing attribution | [plan-attribution](plugins/gtm-engineer-skills/skills/plan-attribution/SKILL.md) | Decision, touchpoint model and data quality requirements |
| Review customer success | [manage-expansion](plugins/gtm-engineer-skills/skills/manage-expansion/SKILL.md) | Activation, time to value, renewals, expansion and net revenue retention |

## What ships

Eight worksheets, a GTM glossary, a map of eleven tool categories and an optional Python calculator for conversion rates and net revenue retention. The plugin bundles no CRM credentials or external integrations. Use synthetic or aggregated inputs when sharing examples in public.

The workflows independently adapt [*The GTM Engineering Playbook* by Nirmal Shah](https://www.amazon.com.br/dp/B0GWSR5R7Y). To check the package locally, run `python -m unittest discover -s tests -v` with Python 3.10 or later from the repository root.
