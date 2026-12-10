# AI Software Factory — Configuration Options

These are project design defaults, not executable Factory runtime settings. The LLM must collect and confirm applicable options during project intake and record them in a versioned external configuration file. Defaults are proposals unless already mandated by the engineering standards.

| Option | Default | Allowed values | Notes |
|---|---|---|---|
| High availability | true | true / false | Requires suitable infrastructure; explicit opt-out |
| Advanced resilience | true | true / false | Document impact and test both modes |
| Health checks | true | true | Mandatory |
| Security controls | true | true | Mandatory |
| Data integrity | true | true | Mandatory |
| Primary documentation language | en | en | English baseline |
| Additional documentation language | ask user | BCP 47 locale / none | Explicit user choice |
| UI languages | ask user | BCP 47 locale list | Separate from documentation |
| Programming language | ask user | supported language/version | Architect proposes if unspecified |
| Provider plugins | ask user | supported provider IDs | External configuration; validate capabilities |
| Budget | ask user | approved amount and currency | No unapproved expenditure |
| API-first design | true | true where applicable | Document justified non-applicability |
| Web GUI | true | true / justified non-applicability | Headless components may be exempt |
| Container delivery | true | true where applicable | Document justified exceptions |
| Human approval gates | true | true | Mandatory |
| DevOps / SecOps / DevSecOps / SRE standards | true | true | Mandatory evaluation; individual controls proportionate to scope |

## Example project configuration

```yaml
high_availability:
  enabled: true
resilience:
  enabled: true
documentation:
  primary_language: en
  additional_language: null # ask operator; null is unresolved until confirmed
```

Use YAML, TOML, JSON or INI with a documented schema. Never embed credentials or deployment-specific addresses in source. Validate prerequisites, record explicit opt-outs and test supported configurations. Do not treat unavailable infrastructure as successful HA. Do not disable mandatory security or release gates.

See [README](README.md), [SKILL](SKILL.md) and [SRE standard](standards/sre.md). Update this catalog whenever options or defaults change.


**[Automation catalog and dashboard](AUTOMATIONS.md)** — operator-selected automation templates, configurable defaults, approval gates and mandatory GUI/API visibility of execution results for applicable products.
