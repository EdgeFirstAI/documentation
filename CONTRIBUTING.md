# Contributing

This repository holds the EdgeFirst documentation published at https://doc.edgefirst.ai. See [README.md](README.md) for writing conventions and [.github/copilot-instructions.md](.github/copilot-instructions.md) for the site architecture.

## Branches

| Branch | Publishes | Studio links point to | Receives changes from |
|--------|-----------|-----------------------|-----------------------|
| `test` | `test` docs version | `https://test.edgefirst.studio` | Feature pull requests |
| `stage` | `stage` docs version | `https://stage.edgefirst.studio` | Promotion from `test` |
| `saas` | `saas` docs version, the `latest` default | `https://edgefirst.studio` | Promotion from `stage` |
| `main` | Nothing | — | Promotion from `saas` |

All four branches hold the same content. The Studio host is chosen when the site is built, so no branch ever carries renamed links.

`main` mirrors what is in production. Never merge `main`, `saas` or `stage` into `test`, and never start a feature branch from them.

## Pull requests

1. Branch from `test`.
2. Open the pull request against `test`.
3. The `build` workflow runs a strict build with spell check and the `branch-guard` check, using the guard script from the base branch. The guard rejects:
    - pull requests into `test` from `stage`, `saas`, `main` or `promote/*`, or whose history contains commits from `stage`, `saas` or `main`;
    - pull requests into `stage`, `saas` or `main` from anything but the previous branch in the order, from a fork, or whose merge would not leave the target identical to the head.

Merging into `test` publishes the `test` docs version.

## Promotion

Promote one step at a time: `test` → `stage` → `saas` → `main`.

1. In **Actions → promote → Run workflow**, pick `test-to-stage`, `stage-to-saas` or `saas-to-main`.
2. The workflow opens (or refreshes) a pull request from `promote/<source>-to-<target>` into the target. The branch starts at the target and merges the source with the source's tree, so merging the pull request makes the target identical to the source with any merge method.
    - When the target changes while the pull request is open, the workflow rebuilds the branch from the current target and source and updates the description.
    - When the target already matches the source, the workflow closes any open promotion pull request.
3. Read the pull request description. It lists the new commits and any changes that were made directly on the target and will be replaced.
4. Merge the pull request. Merging into `stage` or `saas` publishes that docs version; `saas` also becomes the `latest` default.

You can also open a pull request directly from `test` into `stage`, `stage` into `saas`, or `saas` into `main`. The guard fails it when the target has changes the source does not have; use the workflow in that case.

The workflow needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** enabled. Pull requests opened by the workflow do not trigger the `build` workflow; the source branch was already built when it was published. The workflow runs the guard itself and reports it as the `branch-guard` status on the promotion branch.

To make the guard binding, require the `branch-guard` status check in the rulesets for `test`, `stage`, `saas` and `main`.

## EdgeFirst Studio links

Write `instance.edgefirst.studio` wherever a link or example refers to the Studio instance that matches the docs version:

```markdown
[Sign in to EdgeFirst Studio](https://instance.edgefirst.studio/login)
```

The [studio_instance](hooks/studio_instance.py) build hook replaces the placeholder in page content, templates and the search index. The publish workflow sets `STUDIO_INSTANCE` to the branch name; local builds and pull request builds use `test`.

```bash
STUDIO_INSTANCE=saas uv run properdocs serve
```

The `studio_url()` and `studio_link()` macros in [macros.py](macros.py) use the placeholder, except `project`, which opens the public projects and datasets in production.

### Specific instances

Write the literal host when the text is about one instance rather than the one matching the docs version. Literal hosts are never rewritten.

- Pages that describe the instances or how to connect to each one, such as the `edgefirst-client` server list or the profiler login, write `test.edgefirst.studio`, `stage.edgefirst.studio` and `edgefirst.studio`.
- Public datasets and other content that only exists in production link to `https://edgefirst.studio`.

A hyperlink to `test.edgefirst.studio` or `stage.edgefirst.studio` is a build warning, so strict builds fail. Those hosts are allowed in text and code blocks. A page that must link to one of them sets this in its front matter:

```yaml
---
studio_literal_links: true
---
```
