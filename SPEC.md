# Specification: Unified Agent Workspace

## 1. Problem Statement
Currently, Gemini CLI configurations (skills, commands, and settings) are located within the `projects/planck-iac/` subdirectory. This creates a siloed environment where:
- The agent's specialized skills (TDD, Spec-driven dev, etc.) are only available within one project.
- Slash commands like `/spec` or `/plan` are not accessible when working at the root level.
- Multi-project orchestration is difficult because the agent lacks a global view of the `./projects/` directory.

## 2. Goals
- **Centralization**: Move all `.gemini/` configurations and `GEMINI.md` to the workspace root (`/multi-team-agentic/`).
- **Global Context**: Enable the agent to understand and manage all sub-projects within the `./projects/` folder.
- **Shared Skills**: Make advanced engineering skills (Agent Skills) available across the entire workspace.
- **Unified Workflow**: Standardize the `/spec` -> `/plan` -> `/build` workflow for any project in the repository.

## 3. Technical Approach

### 3.1. Directory Structure Migration
- Move `projects/planck-iac/.gemini/` to `./.gemini/`.
- Move `projects/planck-iac/GEMINI.md` to `./GEMINI.md`.
- Ensure the root `.gemini/` contains:
    - `agents/`: Custom roles (AWS Architect, DevOps, etc.).
    - `commands/`: Slash commands from `agent-skills`.
    - `skills/`: The core SKILL.md files.
    - `settings.json`: Auto-approval policies and MCP server configs.

### 3.2. Configuration Generalization
- **`settings.json`**: Review `tools.allowed` to ensure they cover the needs of all potential projects.
- **`GEMINI.md`**: Update the instructions to act as a "Workspace Orchestrator" that knows how to navigate into `projects/<project-name>`.
- **MCP Servers**: Keep GitLab and AWS MCP servers active at the root level.

### 3.3. Project-Specific Instructions
- Keep a minimal `GEMINI.md` (or similar) in individual project folders if they have unique architectural requirements, or use subdirectory instructions as supported by Gemini CLI.

## 4. Verification Plan
- [ ] Run `/commands reload` at the root and verify all commands are active.
- [ ] Run `/skills list` and verify all Agent Skills are discovered.
- [ ] Test the `/spec` command from the root level.
- [ ] Verify that MCP tools (GitLab/AWS) still function correctly when called from the root.

## 5. Success Criteria
- Gemini CLI can successfully execute any `/command` from the root directory.
- The agent can answer questions about `planck-iac` and other projects in `./projects/` without needing to be "inside" their specific folders.
- Tool auto-approval works consistently across the entire workspace.
