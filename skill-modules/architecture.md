# Architecture — AI Software Factory

## Mandatory architecture standard
Read and apply [Architecture and engineering](../standards/architecture.md) and [Security](../standards/security.md) before design approval. The Architect, Security Engineer and QA jointly verify ADRs, threat model, API contracts and ATP. Apply proportionally; record evidence and exceptions.

## Configuration by Design — mandatory

**Configuration by Design:** prohibit hardcoded deployment-specific IP addresses, subnets, URLs, endpoints, hostnames, FQDNs, ports and filesystem paths in application code. Use external versioned configuration schemas, YAML/TOML or equivalent files, environment overrides and DNS-based service discovery where appropriate. Validate configuration at startup; document defaults, precedence and examples. Store credentials and tokens separately in secret managers or mounted secrets, never in source, images or plaintext configuration committed to Git. Support environment-specific configuration without rebuilding images. CI must detect hardcoded deployment values and require documented exceptions for protocol constants, public documentation links, loopback and synthetic test fixtures. Test portability across environments.

## External identity and credential configuration

Use standard external configuration formats (YAML, TOML, JSON or INI, with a documented schema). Never hardcode usernames, account identifiers, passwords, API keys or tokens. Configure usernames externally; retrieve passwords and other secrets from Vault or equivalent secret managers or securely mounted secrets. Never commit real credentials to Git or embed them in OCI images. Validate configuration and scan source, configuration and images for embedded credentials in CI.

## Vendor-neutral plugin architecture — mandatory

**Vendor-Neutral & Plugin-Based Architecture by Design:** isolate vendor-specific and replaceable technology integrations behind versioned, documented, vendor-neutral interfaces and capability contracts. Implement provider-specific behavior in dedicated plugins/adapters, not the core. Select, enable and configure plugins through external standard YAML, TOML, JSON or INI configuration with validated schemas; support multiple named instances where applicable. Keep endpoints, identities and secret references external. Provide a plugin SDK, lifecycle, compatibility matrix, capability discovery, contract tests, failure isolation, scoped permissions and documented extension examples. Do not silently assume feature parity between providers. Require ADRs for unavoidable core technology dependencies and document portability limits; avoid unnecessary abstraction. Validate provider substitution without core changes or image rebuild where supported; new plugins may require their own OCI artifact. No implementation or tests implied.
