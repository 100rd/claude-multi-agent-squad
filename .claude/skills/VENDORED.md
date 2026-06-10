# Vendored Skills — Provenance Index

This repo vendors external Claude Code agent skills (SKILL.md + references) so agents have
an offline, version-pinned knowledge base. Each skill keeps its upstream `LICENSE`. This
index is the authoritative provenance + license record for license compliance.

> **Vendored on 2026-06-10** unless noted. To refresh a skill, re-pull from its upstream
> (see each repo) and re-verify the LICENSE before trusting it. GitHub's license label is
> unreliable (`NOASSERTION` ≠ no license) — always read the LICENSE body.

## IaC (own per-skill VENDORED.md with refresh steps)

| Skill | Upstream | Author | License | Notes |
|-------|----------|--------|---------|-------|
| `terraform-skill` | antonbabenko/terraform-skill @ v1.17.1 | Anton Babenko | Apache-2.0 | Diagnose-first TF/OpenTofu router. See its `VENDORED.md`. |
| `terragrunt-skill` | jfr992/terragrunt-skill @ main | Juan Reyes | Apache-2.0 | Community, opinionated 3-repo pattern. See its `VENDORED.md`. |

## DevOps / Platform / SRE batch (2026-06-10)

| Skill | Upstream (owner/repo · path) | License | Domain |
|-------|------------------------------|---------|--------|
| `kubernetes-skill` | LukasNiessen/kubernetes-skill · `/` (SKILL.md + references) | MIT | k8s/EKS — failure-mode workflow, EKS/GKE/AKS refs, GitOps controllers, Helm/Kustomize |
| `gitops-workflow` | wshobson/agents · `plugins/kubernetes-operations/skills/gitops-workflow` | MIT | ArgoCD + Flux, sync policies |
| `github-actions-generator` | akin-ozer/cc-devops-skills · `devops-skills-plugin/skills/github-actions-generator` | Apache-2.0 | CI — scaffold workflows/actions |
| `github-actions-validator` | akin-ozer/cc-devops-skills · `.../github-actions-validator` | Apache-2.0 | CI — actionlint/act validation |
| `promql-generator` | akin-ozer/cc-devops-skills · `.../promql-generator` | Apache-2.0 | Observability — author PromQL/rules/alerts |
| `promql-validator` | akin-ozer/cc-devops-skills · `.../promql-validator` | Apache-2.0 | Observability — validate PromQL |
| `slo-architect` | alirezarezvani/claude-skills · `engineering/skills/slo-architect` | MIT | SRE — SLI/SLO/error-budget math |
| `secrets-vault-manager` | alirezarezvani/claude-skills · `engineering/skills/secrets-vault-manager` | MIT | Secrets — Vault patterns, rotation, cloud stores |
| `gcp-cloud-architect` | alirezarezvani/claude-skills · `engineering-team/skills/gcp-cloud-architect` | MIT | GCP arch (held for future — current usage ≈ 0) |
| `azure-cloud-architect` | alirezarezvani/claude-skills · `engineering-team/skills/azure-cloud-architect` | MIT | Azure arch (held for future — current usage ≈ 0) |
| `terraform-style-guide` | hashicorp/agent-skills · `terraform/code-generation/skills/terraform-style-guide` | **MPL-2.0** | TF companion — HashiCorp style guide |
| `terraform-test` | hashicorp/agent-skills · `terraform/code-generation/skills/terraform-test` | **MPL-2.0** | TF companion — native `terraform test`, mocks, CI |
| `terraform-search-import` | hashicorp/agent-skills · `terraform/code-generation/skills/terraform-search-import` | **MPL-2.0** | TF companion — import blocks / discovery |
| `refactor-module` | hashicorp/agent-skills · `terraform/module-generation/skills/refactor-module` | **MPL-2.0** | TF companion — module refactor (moved blocks) |

### License notes
- **MPL-2.0** (the 4 HashiCorp skills): weak, file-level copyleft. Keep the `LICENSE` file and
  file headers intact; if any MPL file is modified in place, that file's source must stay available.
  We vendor them unmodified — safe. Do not strip notices.
- **Apache-2.0 / MIT**: attribution-only. Keep the `LICENSE` file in each skill directory.

### Relationships
- `kubernetes-skill` + `gitops-workflow` pair for EKS-on-ArgoCD work.
- `terraform-*` + `refactor-module` extend the vendored `terraform-skill`; `terragrunt-skill` wraps both.
- `promql-*` + `slo-architect` pair for the kube-prometheus-stack + SLO workflow.

## Not vendored (deliberate)
- **Depth add-ons** skipped this round: wshobson k8s-security-policies / k8s-manifest-generator, alirezarezvani incident-response.
- **ahmedasmar/devops-claude-skills `gitops-workflows`** — best ArgoCD/ApplicationSets/Argo-Rollouts-canary/ESO match, but **NO LICENSE upstream** → not vendorable until relicensed (open an issue).
- **ECC-bundle covers**: docker-patterns, deployment-patterns, dashboard-builder, github-ops, database-migrations, security-scan, canary-watch — no external duplicate vendored.

## Gaps with NO upstream skill (author in-house, separate effort)
AWS Control Tower / Transit Gateway / landing-zone · Karpenter · Cilium · Argo Rollouts (canary)
· External Secrets Operator manifests · OpenTelemetry. Source material: this org's real
`infra/` + `argocd/` configs.
