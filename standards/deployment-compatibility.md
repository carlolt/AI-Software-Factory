# Deployment and Virtualization Compatibility

Mandatory for every product. Publish an English deployment compatibility matrix identifying platform, version, architecture, prerequisites, minimum/recommended sizing, installation method, limitations and validation evidence. Distinguish planned, tested, unsupported and unknown; never claim compatibility without tests.

## Target environments
Evaluate VMware ESXi/vSphere, Proxmox VE, KVM/QEMU, Hyper-V, OpenStack, bare metal, Nutanix AHV and VirtualBox (development). Primary Linux guest target Rocky Linux 9; evaluate supported Ubuntu LTS, Debian, RHEL, AlmaLinux, Raspberry Pi OS 64-bit and Windows WSL2 for development. Validate OCI images on AMD64 and ARM64 where dependencies permit. Docker Compose is the initial delivery target; evaluate Podman, Kubernetes, K3s, OpenShift and AWS/GCP/Azure as appropriate. Cloud support is optional, not mandatory for operation.

## Delivery and validation
Deliver prebuilt versioned OCI images including documentation, Compose manifests, optional Helm charts, configuration examples and automated deployment using Ansible/Terraform/OpenTofu where appropriate. Document host/runtime versions, CPU/RAM/storage/network/GPU requirements, persistent volumes, secrets, TLS, firewall ports, backup/restore, upgrade/rollback and HA. Test fresh installation, health checks, functionality, restart, persistence, upgrade, rollback and recovery. Record platform versions and measured resource usage. Prioritize Rocky Linux 9 guests on VMware and Proxmox for the initial lab; expand based on demand and evidence. No platform has been validated by this policy alone.


## Installation guide and server/client requirements — mandatory

**Installation Guide & System Requirements:** every product release must include a standalone, versioned installation guide in HTML and PDF, in English (additional languages optional), packaged with the documentation OCI image. Publish separate server-side and client-side requirements tables with minimum and recommended CPU, RAM, storage, architecture, supported OS/version, virtualization, container runtime, browser/version, network bandwidth, DNS, ports, TLS, firewall, permissions, dependencies and GPU/VRAM where applicable. Distinguish mandatory and optional requirements, tested compatibility and estimates. Include prerequisites, preflight checks, exact copyable installation steps, external configuration and secrets, plugin setup, verification, troubleshooting, upgrades, rollback and uninstall. QA must validate installation on clean supported environments and record actual results; missing mandatory documentation or validation blocks release.


## Documentation language selection — mandatory
At project intake, ask the operator: **Which additional language would you like to use for your product documentation?** English is the default; the operator selects the additional language (or explicitly opts for English only). Record locale(s) in project requirements. Apply the choice to user, installation, administration and developer manuals in HTML and PDF. Ask separately which UI locales are required. Italian is an example, not a mandatory second language. This rule supersedes earlier fixed English/Italian requirements; the Factory's own English and Italian guides remain available.
