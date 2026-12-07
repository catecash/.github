# Developer onboarding: catecash-profile

## Start here

This repository contains the organization profile and roadmap sync. Start with [README](README.md) for the current behavior and operating instructions. Read any local `AGENTS.md`, `CONTRIBUTING.md`, `CODEX.md`, and security guidance before changing code. This workspace contains independent Git repositories; run Git commands inside this repository.

Read [README](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), and the public [profile](profile/README.md).

## Local project test wallets

The OpenZcash workspace keeps three reusable Catecash project test wallets in `../../.local/catecash-test-wallets/` (relative to this repository). Read `../../.local/catecash-test-wallets/README.md` before using them. Use the `devnet/` wallet for local Devnet development, `testnet/` for public Testnet checks, and `mainnet/` for carefully scoped Mainnet checks. Match the wallet to its network when opening it. These fixtures are separate from older `~/.catecash` fixtures and `wallet-vault`.

This local directory must stay outside Git and Docker build contexts. Never commit wallet files, recovery words, keys, passwords, or other wallet material. If the directory is absent on a different machine, ask the project owner for access to the fixtures.

## Shared development workflow

Follow the [Catecash development workflow](https://github.com/catecash/.github/blob/main/docs/DEVELOPMENT_WORKFLOW.md) for project item selection, solution and step planning, parallel work, verification, pushes, and status updates. Apply the repository-specific checks and release instructions below.

## Local verification

`python3 scripts/sync-roadmap.py` for roadmap changes; inspect the generated diff.

For release builds, follow the [cross-project build input integrity requirement](docs/ARCHITECTURE.md#nonfunctional-requirement-build-input-integrity): verify locked Cargo and JavaScript dependencies, iOS dependencies and downloaded build artifacts, and pinned SHA-256 downloads before use, then check the recorded input provenance and artifact digest before deployment. Treat missing or mismatched integrity as a failed build or promotion.

## Naming conventions

Use descriptive `kebab-case` filenames for new Markdown and artwork assets. Preserve public names, capitalization, link targets, and the established profile layout. Use `snake_case` for Python helpers.

## Review and release

Check public links, claims, and image rights. Record the source for roadmap changes and review rendered Markdown.
