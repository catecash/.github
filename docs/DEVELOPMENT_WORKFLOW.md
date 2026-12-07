# Catecash development workflow

Use this guide with the affected repository's `DEVELOPER_ONBOARDING.md`, `AGENTS.md`, README, contribution rules, and release instructions. Keep each request focused on one observable outcome. The [Catecash Roadmap](https://github.com/orgs/catecash/projects/1) is the record for tracked work.

## Select and plan the work

1. Find a project item by listing assigned items in priority order, showing open items for manual selection, or opening an item the developer names. Show its repository, target branch or network, status, dependencies, and acceptance criteria. Ask the developer to select an item when none was named.
2. Inspect the repository instructions, current branch, `git status --short`, affected code, and tests. Preserve unrelated local changes. Define the expected behavior and the evidence that will prove completion.
3. Offer feasible solutions and their tradeoffs. Let the developer select or refine the approach.
4. Before writing the step list, identify tasks that can run in parallel and the dependencies or shared files that constrain them. Ask Codex to execute independent, approved tasks in parallel and integrate their results before verification. Write small, reviewable steps with a check and expected result for each. Show which steps are parallel and which must follow earlier work.
5. Review the approach, steps, acceptance criteria, and known risks with the developer. After approval, record the plan on the GitHub project item and link its issue or pull request when available.

## Execute and verify

Work through the approved steps. Make the smallest coherent change, run its narrow check, and inspect the result and diff. Run independent approved tasks in parallel when their files and effects do not conflict, then integrate and check the combined result. If a check fails, identify the cause, adjust the affected step, and rerun it.

Make routine implementation decisions and continue when the risk is tolerable. If a step becomes complex or materially risky, write a focused subplan, record it on the project item, and seek a decision only for the part that needs one. Keep the plan current as evidence changes.

After the last step, run the repository's checks and exercise the affected user or operator flow. Compare the result with the acceptance criteria. Report commands, observed results, and remaining limits. For work that depends on a node, browser, GPU, or external service, test the affected flow in a local or test environment and record its version and configuration. For documentation changes, check links and commands.

## Review, push, and update the item

Review the full diff for scope, generated files, credentials, wallet material, and accidental network or deployment changes. Prepare a focused pull request with the reason for the change, observable result, tests, risks, and rollback or migration notes when relevant. Follow the repository's review, CI, and release rules before merging or deploying.

Before a push, confirm the repository, remote, branch, and exact changes. Check tracked and staged files for secrets. Push only the intended commits, then verify the remote branch contains them. For each Catecash repository push, post the workspace-required update on the associated pull request or pushed commit using **What was asked**, **What was done**, **What was tested**, and **Outstanding and next**. Include the repository, branch, and commit link in the update and the report to the requester.

Record the commit link, checks and results, remaining work, and next action on the project item. Set its status from the acceptance evidence. Keep it in review or another appropriate state while CI, review, merge, release, or acceptance criteria remain open. A push alone does not complete an item.

## Prompt to start a project item

> Show my assigned Catecash project items by priority, or show open items for me to choose. For the selected item, inspect the repository and propose solutions. Before drafting the steps, identify tasks that can run in parallel and any dependencies or shared-file conflicts. Draft small verifiable steps for my review. After I approve the plan, record it on the project item, execute independent approved tasks in parallel, verify the integrated result, and link the pushed commit and test evidence. Update the plan for complex or risky work and keep the item status aligned with its acceptance criteria.
