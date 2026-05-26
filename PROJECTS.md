# Workspace Map: Multi-Team Agentic

This document provides a high-level overview of the projects within this workspace and their interdependencies. This serves as the primary context for the **Workspace Orchestrator**.

## Projects Overview

| Project Name | Role | Tech Stack | Key Dependencies |
| :--- | :--- | :--- | :--- |
| **`planck-iac`** | Multi-cloud IaC Platform (AWS/GCP) | Terragrunt Stacks, Terraform | Internal modules, catalog |
| **`planck-terragrunt-catalog`**| Reusable GCP infra components | Terragrunt, Terraform | Primary source for `planck-live-terraform-gcp` |
| **`planck-live-terraform-gcp`**| Pure Terraform GCP Mono-repo | Terraform | `planck-terragrunt-catalog` |
| **`manifest`** | Next-gen Platform Manifest (V2) | Helm, Python (CLI), GCP | Kubernetes manifests, ArgoCD |
| **`santacloud`** | Planck IaC / DNS Management | Python (Poetry), Makefile | DNS, IPAM |
| **`generic-ci`** | Shared GitLab CI Pipelines | GitLab CI, Python, Java | Used across all projects for CI/CD |
| **`ci-docker-images`** | Base & Tooling Docker Images | Docker, ArgoCD, Python, Java | Provides images for `generic-ci` |

## Project Relationships

```mermaid
graph TD
    Catalog[planck-terragrunt-catalog] -->|Provides Modules| LiveGCP[planck-live-terraform-gcp]
    Catalog -->|Provides Units| PlanckIaC[planck-iac]
    CIDocker[ci-docker-images] -->|Builds Images| GenericCI[generic-ci]
    GenericCI -->|Runs CI for| AllProjects[All Projects]
    Manifest[manifest] -->|Deploys to| Kubernetes[GKE Clusters]
    SantaCloud[santacloud] -->|Manages| DNS[Infrastructure DNS/IPAM]
```

## Directory Structure Patterns
- **Terragrunt**: Used in `planck-iac` and `planck-terragrunt-catalog`.
- **Terraform**: Mono-repo pattern in `planck-live-terraform-gcp`.
- **Helm/K8s**: Centralized in `manifest`.
- **Python**: Tooling in `santacloud`, `manifest`, and `generic-ci`.

## Orchestration Guidance
1. **Cross-Project Changes**: When modifying `planck-terragrunt-catalog`, always check the impact on `planck-live-terraform-gcp`.
2. **CI Updates**: Changes in `ci-docker-images` or `generic-ci` may require re-running pipelines across the entire workspace.
3. **Infrastructure Flow**: Infra changes flow from `modules` -> `catalog` -> `live/stacks`.
