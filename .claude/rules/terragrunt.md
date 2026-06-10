# Terragrunt Rules

> Applied to `**/*.hcl` (root.hcl, terragrunt.hcl, terragrunt.stack.hcl, account/region/env.hcl)
> per `.claude/profiles/infra/terraform-module.yaml`. Hard, repo-enforced rules below; all
> depth lives in the vendored skill — do not restate from memory:
>
> - Router: [`.claude/skills/terragrunt-skill/SKILL.md`](../skills/terragrunt-skill/SKILL.md)
> - Depth: `.claude/skills/terragrunt-skill/references/` (12 files — see SKILL.md Quick Navigation)
> - Provenance + ⚠️ caveats: [`VENDORED.md`](../skills/terragrunt-skill/VENDORED.md) (community skill, opinionated)
>
> Terragrunt wraps OpenTofu/Terraform — the [terraform rules](terraform.md) and the
> `terraform-skill` still apply to the module HCL underneath.

## Non-negotiable

1. **No `apply` from agents or feature branches.** `terragrunt run --all apply` / `terragrunt stack run apply` are CI/CD only, from `main` after merge. (`never_apply: true` in the profile.)
2. **Verification loop before every PR**: `terragrunt hclfmt` → `terragrunt run --all validate` → `tflint`/`checkov` on the underlying modules → `terragrunt run --all plan`. All clean; capture the plan for the Draft PR.
3. **Never destroy** without a reviewed `plan -destroy` and explicit human confirmation. `run --all` multiplies blast radius — scope it.
4. **No secrets in `*.hcl`, `inputs`, or state.** Source from a secret manager; never commit credentials or `.tfvars` with secrets.
5. **Remote state with locking, always** (S3 + DynamoDB / `use_lockfile`). One state key per unit.

## Structure & authoring

- Respect the existing project layout. The skill's three-repo Catalog/Live/Module pattern is *a* valid approach, **not** mandatory — if the project already has a Terragrunt structure, follow it (see `VENDORED.md`).
- Keep `root.hcl` DRY: backend, provider-generate, and common inputs live there; units stay thin.
- Units pass config via `inputs`/`values.xxx`; wire cross-unit data through `dependency` blocks with `mock_outputs` for plan-time, not hardcoded ARNs.
- Pin module sources by version (Git ref / registry version) in unit `terraform { source = ... }`.
- Run `terragrunt hclfmt` on every `.hcl` before commit.

## Owning agent

`.claude/agents/operations/devops-engineer.md` owns Terragrunt orchestration and CI/CD;
`terraform-engineer` owns the module HCL it wraps.
