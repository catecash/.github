# Catecash developer best practices

Use this guide for Catecash repository work alongside the affected repository's `DEVELOPER_BEST_PRACTICES.md`, `DEVELOPER_ONBOARDING.md`, `AGENTS.md`, and contribution and release instructions. Repository-specific safety and release rules still apply.

## Author actions, then plan and execute

Keep action authoring, subaction discovery, execution planning, and execution as separate phases. Do not treat a list of actions as an execution plan or start implementing it before the developer has reviewed the action graph.

1. **Author the root action.** State the outcome the user wants, its scope, and how completion will be checked. Ask the coding agent to list every action it believes is needed to finish that root action. Present the proposed actions to the user for review.
2. **Identify subactions.** For every proposed action, separately ask the coding agent which subactions are needed to complete it. Repeat for each subaction until every branch reaches an atomic action: one clear outcome, known inputs, and a checkable completion result. Mark unknowns, decisions, and conditional branches explicitly. Present each proposed expansion to the user for review; revise it before treating it as approved.
3. **Record the approved action graph.** Add the reviewed root action, actions, and subactions to the appropriate [Catecash GitHub project](https://github.com/orgs/catecash/projects). Preserve parent-child relationships, dependencies, acceptance checks, and decisions so every item can be traced to the root action. If the appropriate project is unclear, ask the user to select it before adding items. Keep new discoveries in a proposed state until the user reviews them, then update the project graph.
4. **Define the execution plan.** Only after the graph has been reviewed and recorded, determine the dependency order, ready atomic actions, owners, and verification steps. Present the plan for user review. The graph describes *what* must be done; the plan describes *when and how* to do it.
5. **Execute the approved plan.** Assign ready atomic actions to the coding agent and record progress and results on their project items. When execution reveals more work, return to subaction discovery and user review, update the graph, then revise the plan before executing the new actions.
6. **Publish and close completed actions.** When a code action passes its completion checks, commit and push its code to the intended GitHub repository and branch, following the repository's push rules. Verify the remote branch contains the commit, then record the repository, branch, and pushed commit hash or link on the corresponding GitHub project action. Set that action's project status to done only after the push and project record are complete. Keep the status accurate when work is still in progress or blocked, and roll completion up to parent actions only when their required subactions are done.

## Build and test handoff

When assigning a task that starts a build or test, explicitly tell the coding agent to start it and **not actively monitor, poll, or wait for its completion**. The developer will manually remind the agent when to check results.

When the developer asks the agent to check a build or test, that request authorizes **only a result check**. Report whether it passed, failed, or is still running, with the command and any concise evidence needed to identify the result. Do not investigate a failure, edit files, rerun the command, or take another action on the basis of that check until the developer gives a separate instruction. A result check does not imply approval for follow-up work.

## Work within the repository

Read the local guidance before changing code. Preserve unrelated changes, make each leaf task reviewable, and keep credentials and wallet material out of commits and build contexts. Use the repository's verification and release procedures when the developer directs the next step.

Follow [repository naming conventions](REPOSITORY_NAMING.md) for new repository names. That document is the shared naming reference and will be expanded as conventions are added. Follow the affected repository's onboarding guide for code, file, and public interface names.
