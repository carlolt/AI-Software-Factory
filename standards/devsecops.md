# DevSecOps by Design — mandatory
Read devops.md, secops.md and security.md together.
- Shift-left: security requirements, threat model, privacy review and acceptance criteria before implementation; independent security review.
- Pipeline security: least-privilege runners, isolated builds, protected branches, reviewed changes, pinned dependencies/actions and no secrets in logs.
- Automated gates: SAST, DAST, SCA, secret scanning (including Git history), IaC scanning, container scanning, license checks and API security tests; choose tools proportionately and record versions/results.
- Supply chain: generate SPDX or CycloneDX SBOM, build provenance, sign artifacts and verify signatures/digests before promotion; evaluate SLSA levels and attestations.
- Continuous security: recurring CVE checks, patch management, runtime monitoring, SIEM and incident response feedback into backlog.
- Standards mapping: evaluate current applicable OWASP ASVS/Top 10/API and LLM risks, NIST SSDF, CIS Benchmarks, ISO 27001, SLSA, OpenGitOps and DORA metrics; record version, applicability and evidence, not blanket compliance claims.
- Release gate: require successful mandatory checks, independent review where available, documented exceptions with owner and expiry, human approval and reproducible evidence. No unapproved production deployment. Mark unavailable checks NOT RUN and block release when mandatory.
