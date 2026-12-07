# Catecash developer best practices

Use this guide for Catecash repository work alongside the affected repository's `DEVELOPER_BEST_PRACTICES.md`, `DEVELOPER_ONBOARDING.md`, `AGENTS.md`, and contribution and release instructions. Repository-specific safety and release rules still apply.

## Plan with a coding agent

1. State the goal and ask the coding agent for the complete list of tasks needed to reach it. Include acceptance criteria, dependencies, and the checks that would show each task is done.
2. Review that list with the developer before implementation. Resolve unclear scope and split vague tasks into smaller subtasks. Continue until each leaf task has one clear outcome, known inputs, and a checkable result that the developer is comfortable assigning.
3. Keep the parent tasks and leaf tasks as a tree. Record dependencies and the order of execution. Execute the approved leaves with the coding agent, update the tree when findings change the work, and report progress against the tree.

## Build and test handoff

When assigning a task that starts a build or test, explicitly tell the coding agent to start it and **not actively monitor, poll, or wait for its completion**. The developer will manually remind the agent when to check results.

When the developer asks the agent to check a build or test, that request authorizes **only a result check**. Report whether it passed, failed, or is still running, with the command and any concise evidence needed to identify the result. Do not investigate a failure, edit files, rerun the command, or take another action on the basis of that check until the developer gives a separate instruction. A result check does not imply approval for follow-up work.

## Work within the repository

Read the local guidance before changing code. Preserve unrelated changes, make each leaf task reviewable, and keep credentials and wallet material out of commits and build contexts. Use the repository's verification and release procedures when the developer directs the next step.

Follow [repository naming conventions](REPOSITORY_NAMING.md) for new repository names. That document is the shared naming reference and will be expanded as conventions are added. Follow the affected repository's onboarding guide for code, file, and public interface names.
