# Developer onboarding: catecash-profile

## Start here

This repository contains the organization profile and roadmap sync. Start with [README](README.md) for the current behavior and operating instructions. Read any local `AGENTS.md`, `CONTRIBUTING.md`, `CODEX.md`, and security guidance before changing code. This workspace contains independent Git repositories; run Git commands inside this repository.

Read [README](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), and the public [profile](profile/README.md).

## Local project test wallets

The OpenZcash workspace keeps three reusable Catecash project test wallets in `../../.local/catecash-test-wallets/` (relative to this repository). Read `../../.local/catecash-test-wallets/README.md` before using them. Use the `devnet/` wallet for local Devnet development, `testnet/` for public Testnet checks, and `mainnet/` for carefully scoped Mainnet checks. Match the wallet to its network when opening it. These fixtures are separate from older `~/.catecash` fixtures and `wallet-vault`.

This local directory must stay outside Git and Docker build contexts. Never commit wallet files, recovery words, keys, passwords, or other wallet material. If the directory is absent on a different machine, ask the project owner for access to the fixtures.

## Working with Codex, step by step

Keep each ChatGPT request focused on one outcome. Review the result before sending the next request. Avoid long prompts that bundle unrelated tasks or many instructions.

1. Give Codex one observable outcome: the repository, branch, target network or platform, expected behavior, constraints, and what proves completion. Name affected files or flows when known. Replace vague requests such as “improve the wallet” with a reproducible case or acceptance criteria.
2. Have Codex inspect the README, local instructions, current branch and `git status --short`, then trace the affected code and tests. It should report findings and an ordered list of small, reviewable steps before editing. Preserve unrelated local changes.
3. Execute the first step. Make the smallest coherent code and documentation change, then run the narrow check that covers it. Inspect the result and diff before starting the next step. Repeat this implement → check → inspect loop; do not make the whole change in one pass.
4. When a check fails, identify the cause, adjust that step, and rerun the affected check. If a requirement is unclear, state the exact decision needed and continue work that does not depend on it. Keep the plan current as evidence changes.
5. After the last step, run the repository checks below and exercise the affected user or operator flow. Compare the result with the original acceptance criteria. Report commands, observed results, and remaining limits. Avoid claims such as “looks good” without evidence.
6. Review the full diff for scope, generated files, credentials, wallet material, and accidental network or deployment changes. Prepare a focused review with tests and rollback or migration notes when relevant. Follow the repository's approval and release rules before pushing or deploying.

A useful prompt is: “In this repository, change [specific behavior] on [network/platform]. Success means [observable result]. Read the local instructions and working tree, break the work into small steps, execute and verify each step, then report the diff and test evidence. Preserve unrelated changes.”

## GitHub project workflow

Use the GitHub project item as the record for a tracked task. Work on one item and one observable outcome at a time.

1. Find the work by listing items assigned to the developer, sorting by priority, showing open items for manual selection, or opening a named item. Show the repository, branch or target, dependencies, status, and acceptance criteria. Ask the developer to select an item when none was named.
2. Inspect the affected repository and offer feasible solutions with their tradeoffs. Let the developer select or refine the approach. Turn it into small steps with a check and expected result for each step.
3. Review the plan with the developer. Once approved, record the chosen approach, steps, acceptance criteria, and known risks on the GitHub project item. Keep the item linked to its issue or pull request when available.
4. Work through the approved steps using the implement, check, and inspect loop above. Make routine implementation decisions and continue when the risk is tolerable. If a step becomes complex or materially risky, write a focused subplan, record it on the project item, and seek a decision only for the part that needs one. Update the plan when findings change.
5. Verify the acceptance criteria and review the full diff before publishing. Confirm the repository, remote, branch, and exact files to push. Push only the intended changes, then verify the remote branch contains the commit. Record the commit link, checks and results, remaining work, and next action on the project item. Follow the workspace push update rules for Catecash repositories.
6. Set the item status from the evidence. A push alone does not complete an item. Leave it in review or another appropriate state while CI, review, merge, release, or acceptance criteria remain open.

A project task prompt is: “Show my assigned Catecash project items by priority, or show open items for me to choose. For the selected item, inspect the repository, propose solutions, then draft small verifiable steps for my review. After I approve the plan, record it on the project item, implement and check each step, update the plan for complex or risky work, and link the verified pushed commit and test results. Keep the item status aligned with the remaining acceptance criteria.”

## Local verification

`python3 scripts/sync-roadmap.py` for roadmap changes; inspect the generated diff.

For release builds, follow the [cross-project build input integrity requirement](docs/ARCHITECTURE.md#nonfunctional-requirement-build-input-integrity): verify locked Cargo and JavaScript dependencies, iOS dependencies and downloaded build artifacts, and pinned SHA-256 downloads before use, then check the recorded input provenance and artifact digest before deployment. Treat missing or mismatched integrity as a failed build or promotion.

For changes that depend on a running node, browser, GPU, or external service, also exercise the affected flow in a local or test environment and note its version and configuration. A documentation-only change needs a link and command review.

## Naming conventions

Use descriptive `kebab-case` filenames for new Markdown and artwork assets. Preserve public names, capitalization, link targets, and the established profile layout. Use `snake_case` for Python helpers.

## Review and release

Open a focused pull request with the reason for the change, the observable result, test evidence, risks, and rollback or migration steps where relevant. Request review from someone familiar with the affected component. Resolve review feedback and rerun affected checks before merging. Use repository CI and release instructions as the release gate; do not treat a local build as deployment approval.

Check public links, claims, and image rights. Record the source for roadmap changes and review rendered Markdown.

For a Catecash repository push, follow the workspace [GitHub push and secret rules](../../AGENTS.md). Confirm repository, remote, branch, and staged changes before pushing. After each push, verify the remote commit and post the required update on its PR or commit.
