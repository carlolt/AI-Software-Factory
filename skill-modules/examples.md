# Examples — AI Software Factory

## Complete example — source and destination repositories

Copy this prompt into your preferred LLM:

```text
Factory instructions (source):
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md

Destination repository (where the product code belongs):
https://github.com/your-account/your-project

Programming language: Python 3 (application), Ansible YAML (configuration automation), Terraform HCL (virtual infrastructure, where applicable).
Documentation languages: English and [your chosen additional language].
Goal: Build an automated hardware discovery and AI installation workflow.

Read the Factory skill and its required references.
Inspect the destination repository and orchestrate the required agents.
Propose the architecture, implementation plan and acceptance tests.
After my approval, generate code, tests and documentation on a
separate branch of the destination repository and prepare a draft PR.
Do not modify the Factory repository, merge or deploy without approval.
If you lack repository access, return files and patches for manual use.
```

For your own project, replace the destination URL and goal. For a new product, use an authorized empty repository or request a proposed repository structure before creation. The Factory repository is read-only for ordinary product development.
