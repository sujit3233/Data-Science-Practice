# Git and GitHub — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What is Git versus GitHub?

Git is a distributed version control system. GitHub hosts Git repositories and collaboration tools.

## Q02 — What are working tree, staging area and commit?

The working tree contains edited files; staging selects changes for the next commit; a commit stores a snapshot and metadata.

## Q03 — Explain git add, commit and push.

add stages changes, commit records a local snapshot, and push transfers commits and updates remote refs.

## Q04 — Fetch versus pull?

fetch downloads refs and objects without integrating them into the current branch; pull fetches and then integrates by merge or rebase as configured.

## Q05 — What is a branch?

A movable reference to a commit, used to develop changes independently.

## Q06 — Merge versus rebase?

Merge combines histories, often with a merge commit; rebase replays commits on another base and changes commit IDs.

## Q07 — How do you resolve a merge conflict?

Inspect conflicting changes, edit to the intended result, stage the files, complete the operation and run checks.

## Q08 — What is .gitignore?

Rules for ignoring untracked files. It does not automatically remove already tracked files or secrets from history.

## Q09 — How do you undo a shared commit safely?

Use git revert to create a new inverse commit rather than rewriting shared history unnecessarily.

## Q10 — What makes a good README?

Clear purpose, setup, reproducible usage, data provenance, results, limitations and project structure.

## Q11 — What should never be committed?

Credentials, API keys, private data and unnecessary generated artifacts. Rotate any exposed secret; deleting the file alone is insufficient.

## Q12 — What is a pull request?

A proposal to merge changes, enabling review, discussion and automated checks before integration.
