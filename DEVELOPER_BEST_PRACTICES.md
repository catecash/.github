# Developer best practices: catecash-profile

Read [Catecash developer best practices](docs/DEVELOPER_BEST_PRACTICES.md) first. Ask the coding agent for the full task list, review and split vague tasks into atomic leaves, and execute the approved dependency tree. For any build or test, instruct the agent to start it without active monitoring. The developer will prompt a result check; that check reports only passed, failed, or still running and triggers no follow-up action.

## Project checks

`python3 scripts/sync-roadmap.py` for roadmap changes; inspect the generated diff.

For release builds, follow the [cross-project build input integrity requirement](docs/ARCHITECTURE.md#nonfunctional-requirement-build-input-integrity): verify locked Cargo and JavaScript dependencies, iOS dependencies and downloaded build artifacts, and pinned SHA-256 downloads before use, then check the recorded input provenance and artifact digest before deployment. Treat missing or mismatched integrity as a failed build or promotion.

## Review and release

Check public links, claims, and image rights. Record the source for roadmap changes and review rendered Markdown.

## Naming

Use descriptive `kebab-case` filenames for new Markdown and artwork assets. Preserve public names, capitalization, link targets, and the established profile layout. Use `snake_case` for Python helpers.

Use the shared [repository naming conventions](docs/REPOSITORY_NAMING.md). The shared naming document will be expanded as new conventions are defined. Read local `AGENTS.md` and `CONTRIBUTING.md` when present before editing.
