# GitHub collaboration guide

1. One member creates the GitHub repository and invites the other three as collaborators.
2. Everyone clones the repository. Example: `git clone REPOSITORY_URL`.
3. Work on small changes, ideally on a short branch: `git switch -c form-improvement`.
4. Review the changed files: `git status`.
5. Stage only the files actually changed: `git add templates/index.html`.
6. Commit: `git commit -m "Improve shift entry form"`.
7. Push: `git push -u origin form-improvement`.
8. Review and merge the change through GitHub, or agree on a simple direct-commit workflow.

Example messages for actual changes: `Add shift entry form`, `Save assignments to SQLite`, `Show schedule in date order`, `Add edit and delete actions`, `Add validation tests`, `Update setup instructions`.

**Important:** This archive is a prepared starting version. Do not invent historical commits or backdate work. The group should make and document genuine changes as it reviews, adapts and tests the code.
