# Universal LLM usage — no vendor dependency

## Complete example — source and destination repositories

Copy this prompt into your preferred LLM:

```text
Factory instructions (source):
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md

Destination repository (where the product code belongs):
https://github.com/carlolt/PiBrain

Programming language: Python 3 (application), Ansible YAML (configuration automation), Terraform HCL (virtual infrastructure, where applicable).
Documentation languages: English and Italian.
Goal: Build an automated hardware discovery and AI installation workflow.

Read the Factory skill and its required references.
Inspect the destination repository and orchestrate the required agents.
Propose the architecture, implementation plan and acceptance tests.
After my approval, generate code, tests and documentation on a
separate branch of the destination repository and prepare a draft PR.
Do not modify the Factory repository, merge or deploy without approval.
If you lack repository access, return files and patches for manual use.
```

For your own project, replace the destination URL and goal. For a new product, use an authorized empty repository or request a proposed repository structure before creation. PiBrain is a private example and requires permission. The Factory repository is read-only for ordinary product development.

## Quick start for any user
Open your preferred AI chat or coding assistant. Choose one of the following methods. Do not assume the model has browsing, file uploads, GitHub access, code execution or independent agents.

### A. URL (if browsing or GitHub access exists)
Authorize access to the private Factory repository and target repository. Paste:
```text
Read https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
and all required references. Act as Orchestrator.
Target repository: [URL or new project]
Programming language: [preferred language and version, or ask the Architect to recommend one]
Goal: [describe desired software]
Acceptance criteria: [optional initial criteria]
Check your actual capabilities and report the execution mode.
Propose a plan and wait for my approval before writing code.
```
If access fails, use B or C.

### B. File upload
Open UNIVERSAL-PROMPT.md in GitHub and download the raw file. Upload it to the AI chat along with authorized target project files (or a sanitized archive if supported). Say: "Apply the attached Factory instructions to my project. Goal: [goal]. Propose a plan first." Do not upload secrets, personal data or proprietary code without authorization.

### C. Copy and paste (plain text, no tools required)
Open UNIVERSAL-PROMPT.md, copy its entire contents into a new conversation, append the goal and relevant project context. If context limits prevent loading the full file, split it into numbered parts and ask the model to acknowledge each part, then activate only after all parts are received. If the context cannot retain mandatory instructions, use a larger context or stop. Supply relevant target code manually. No browsing or native skills support is necessary for this mode.

### D. Native Agent Skills support
Where supported, package SKILL.md and required references using the host's documented skill directory/import mechanism. See https://agentskills.io/specification. The root file is a portable instruction entrypoint, not a validated installable package; host-specific installation and discovery must be verified.

## Capability negotiation
Before planning, report actual access to Factory instructions, target files, browsing, repository read/write, sandbox execution, independent agents, and context limits. Choose:
- Multi-agent: actual independent workers with authorized tools and isolated workspaces.
- Sequential coding: one assistant executes role-specific stages and available tools; independent review remains unverified unless separately performed.
- Chat only: produce proposed code, file paths, patches, commands and test plans for the user to apply; mark tests NOT RUN and no PR created. Never claim actual edits or execution.
Do not invent tools, agents or results. Ask only for essential missing information. Do not bypass provider or repository permissions.

## Validation and privacy
Test the same small task across different public assistants, recording model/version, mode, instruction coverage, output quality, actual tests, cost and limitations. Publicly available AI services are not necessarily authorized to access private repositories. Review data retention and confidentiality before sharing code. Compatibility is a design goal, not a claim that every model follows the instructions reliably.
