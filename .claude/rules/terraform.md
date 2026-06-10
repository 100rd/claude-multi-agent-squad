# Terraform / OpenTofu Rules

> Applied to `**/*.tf` (and `*.tftest.hcl`) per `.claude/profiles/infra/terraform-module.yaml`.
> These are the **hard, repo-enforced rules**. All depth, patterns, and rationale live in the
> vendored skill — do not restate them from memory:
>
> - Router: [`.claude/skills/terraform-skill/SKILL.md`](../skills/terraform-skill/SKILL.md)
> - Depth: `.claude/skills/terraform-skill/references/` (load on demand — see table in the agent)
> - Provenance: [`VENDORED.md`](../skills/terraform-skill/VENDORED.md) (pinned v1.17.1)

## Non-negotiable

1. **No `terraform apply` from agents or feature branches.** Apply is CI/CD only, from `main` after merge. (`never_apply: true` in the profile.)
2. **Verification loop before every PR**: `fmt -recursive -check` → `validate` → `tflint --recursive` → `checkov -d .` → `plan`. All must pass clean. Capture the `plan` output for the Draft PR.
3. **Never `terraform destroy`** (targeted or full) without `terraform plan -destroy` shown and explicit human confirmation. Never `-auto-approve` on destroy.
4. **No secrets in variables, `.tfvars`, or state.** `sensitive = true` only masks display — the value still lives in state. Use a cloud secret manager or `write_only`/`*_wo` arguments (1.11+).
5. **No local state in teams/production.** Remote backend with locking, always.

## Required per file / block

- Every `variable` has a `description` and an explicit `type`.
- `versions.tf` pins `required_version` and `required_providers`.
- Commit `.terraform.lock.hcl`.
- Block ordering — resources: `count`/`for_each` → args → `tags` → `depends_on` → `lifecycle`; variables: `description` → `type` → `default` → `validation` → `nullable` → `sensitive`. (Full rules: `references/code-patterns.md`.)
- Use `for_each` (not `count`) when list items may be reordered/removed — stable addresses. Refactor via `moved` blocks, never blind text rename.

## Response Contract

Every Terraform/OpenTofu response ends with: assumptions & version floor → risk category → chosen remediation & tradeoffs → validation plan → rollback notes. Verify the runtime floor (`references/code-patterns.md` Feature Guard Table) before emitting a version-gated feature.

## Owning agent

`.claude/agents/engineering/terraform-engineer.md` — defers to this skill, enforces the loop above.
