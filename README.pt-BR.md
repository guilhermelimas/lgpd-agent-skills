# LGPD Agent Skills

![LGPD Agent Skills — Privacy as code — HOC Guard](assets/cover.png)

**Skills abertas de engenharia de privacidade para agentes de código e desenvolvedores**, uma iniciativa HOC Guard. [English](README.md) · [Catálogo](catalog.json) · [Instruções para agentes](AGENTS.md)

A LGPD também vira código. O projeto transforma princípios de privacidade em verificações técnicas rastreáveis antes de um deploy. Cada skill segue a estrutura [Agent Skills](https://agentskills.io/specification).

| Skill | Responsabilidade |
| --- | --- |
| [lgpd-audit](skills/lgpd-audit/SKILL.md) | Auditoria de privacidade LGPD e controle pré-deploy |
| [data-minimization](skills/data-minimization/SKILL.md) | Minimização de dados e finalidade |
| [consent-management](skills/consent-management/SKILL.md) | Consentimento, prova e revogação |
| [sensitive-data](skills/sensitive-data/SKILL.md) | Dados pessoais sensíveis e segurança |
| [privacy-logging](skills/privacy-logging/SKILL.md) | Logs, tokens e telemetria |
| [cookie-compliance](skills/cookie-compliance/SKILL.md) | Cookies, pixels e rastreadores |
| [data-subject-rights](skills/data-subject-rights/SKILL.md) | Direitos dos titulares e solicitações |
| [data-retention](skills/data-retention/SKILL.md) | Retenção, descarte e backups |
| [third-party-privacy](skills/third-party-privacy/SKILL.md) | Fornecedores, SaaS e LLMs |
| [incident-readiness](skills/incident-readiness/SKILL.md) | Incidentes e resposta à ANPD |
| [privacy-by-design](skills/privacy-by-design/SKILL.md) | Privacidade desde a concepção |

## Como usar

### Claude Code

```
/plugin install lgpd --marketplace guilhermelimas/lgpd-agent-skills
```

O comando único exige o Claude Code 2.1.275 ou mais recente. Em versões anteriores, rode `/plugin marketplace add guilhermelimas/lgpd-agent-skills` e depois `/plugin install lgpd@hocguard`. As skills aparecem como `lgpd:lgpd-audit`, `lgpd:privacy-logging` e assim por diante.

### Codex e outros agentes

Clone o repositório e copie as pastas de skills desejadas, com seus arquivos, para o diretório reconhecido pelo seu agente (ex.: .claude/skills ou .agents/skills quando suportado). Consulte a configuração do agente.

### Exemplo de pedido

> Use a skill lgpd-audit para revisar este pull request. Identifique riscos LGPD, cite arquivos e linhas, use dados sintéticos, informe controles não verificados e proponha correções. Não faça deploy.

## Evidências e resultados

Cada controle recebe PASS (evidência suficiente), FAIL (falha demonstrada), UNKNOWN (evidência insuficiente) ou NOT_APPLICABLE (justificado). A severidade é baseada no risco, não apenas na ausência de documentação.

- [Schema JSON](skills/lgpd-audit/assets/report.schema.json) e [exemplo](skills/lgpd-audit/assets/report.example.json).
- [Casos de avaliação](evals/README.md): 34 casos sintéticos, com defeitos e controles para todas as skills, para mostrar tanto o problema que passou quanto o alarme falso, mais pedidos que medem se a skill certa é acionada. Não são um benchmark entre modelos.
- [Escopo legal e fontes](docs/legal-scope.md).
- Validação local: `python3 scripts/validate.py` e `python3 -m unittest discover -s tests -v`.

Não enviamos dados reais para testes, não substituímos validação jurídica e não afirmamos conformidade completa pela análise de código. A licença é [Apache-2.0](LICENSE).

Para configurar publicação e descoberta, veja o [guia de publicação](docs/publishing.md).
