# AI Software Factory — Configuration Options and Defaults

This is the operator-facing policy catalog, not an implemented runtime configuration schema. The LLM must present applicable options at project intake, record choices in a standard external configuration file, and obtain approval before implementation. Defaults are proposed unless already mandated by the Factory standards.

| Option | Default | Override |
|---|---|---|
| High availability | Enabled | Explicit opt-out; validate infrastructure |
| Advanced resilience | Enabled | Explicit opt-out |
| Health checks | Enabled | Mandatory |
| Security and data integrity | Enabled | Mandatory |
| API First | Enabled | Mandatory for applicable interfaces |
| Web GUI | Enabled | Document headless exceptions |
| Container delivery | Enabled | Mandatory where applicable |
| Vendor-neutral plugins | Enabled | Mandatory for replaceable integrations |
| External configuration | Enabled | Mandatory |
| External secrets | Enabled | Mandatory |
| Structured logging and audit | Enabled | Mandatory where applicable |
| Syslog integration | Enabled where applicable | Configure destination; no unauthorized transmission |
| OpenTelemetry | Enabled where applicable | Configure exporter |
| CI/CD, DevSecOps and SRE checks | Enabled | Mandatory applicable gates |
| Production deployment | Disabled | Separate human approval |
| Documentation HTML and PDF | Enabled | Mandatory |
| Primary documentation language | English | English baseline |
| Additional documentation language | Ask operator | User-selected or explicit English-only |
| UI languages | Ask operator | User-selected |
| Programming language | Ask operator | Architect proposes if unspecified |
| Budget | Ask operator | No unapproved expenditure |
| Provider plugins and endpoints | Ask operator | No hardcoded vendor or endpoint |
| Configuration format | YAML (proposed) | TOML, JSON or INI |

## Illustrative configuration
```yaml
high_availability:
  enabled: true
resilience:
  enabled: true
documentation:
  formats: [html, pdf]
  primary_language: en
  additional_language: null # ask operator
deployment:
  production_enabled: false
```

These keys are illustrative, not a claim of executable support. Validate actual schemas and prerequisites. Record all deviations, impacts and approvals. Do not silently downgrade security, integrity or mandatory validation. Test supported modes and document hardware requirements.
