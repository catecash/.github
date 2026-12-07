# Repository naming conventions

Use lowercase `kebab-case` names for new Catecash repositories. Choose a name that describes the repository's purpose without depending on the workspace folder name.

## Developer utilities

Name repositories that contain a developer utility `utility-[noun]-[verb]`:

- `utility` identifies the repository as a developer utility.
- `[noun]` names the thing the utility manages or produces.
- `[verb]` names the action the utility performs.

Use a singular noun and a concise action word. Apply this convention to new utility repositories unless an explicit exception is documented.

## Named exception

`action-relationship-management` (ARM) is a developer utility named for the product's Action Relationship Management concept. Its name intentionally does not use the `utility-[noun]-[verb]` pattern.
