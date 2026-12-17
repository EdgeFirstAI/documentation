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
3. The `build` workflow runs a strict build with spell check and the `branch-guard` check. The guard rejects pull requests into `test` whose history contains commits from `stage`, `saas` or `main`, and pull requests into `stage`, `saas` or `main` from anything but the previous branch in the order.

Merging into `test` publishes the `test` docs version.

## Promotion

Promote one step at a time: `test` → `stage` → `saas` → `main`.

1. In **Actions → promote → Run workflow**, pick `test-to-stage`, `stage-to-saas` or `saas-to-main`.
2. The workflow opens (or refreshes) a pull request from `promote/<source>-to-<target>` into the target. The branch starts at the target and merges the source with the source's tree, so merging the pull request makes the target identical to the source with any merge method.
3. Read the pull request description. It lists the new commits and any changes that were made directly on the target and will be replaced.
4. Merge the pull request. Merging into `stage` or `saas` publishes that docs version; `saas` also becomes the `latest` default.

You can also open a pull request directly from `test` into `stage`, `stage` into `saas`, or `saas` into `main`. Use the workflow whenever the target has drifted, since a direct pull request keeps changes made on the target.

The workflow needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** enabled. Pull requests opened by the workflow do not trigger the `build` workflow; the source branch was already built when it was published.

## EdgeFirst Studio links

Write `instance.edgefirst.studio` wherever a link or example refers to the Studio instance that matches the docs version:

```markdown
[Open the dataset](https://instance.edgefirst.studio/public/projects)
```

The [studio_instance](hooks/studio_instance.py) build hook replaces the placeholder in page content, templates and the search index. The publish workflow sets `STUDIO_INSTANCE` to the branch name; local builds and pull request builds use `test`.

```bash
STUDIO_INSTANCE=saas uv run properdocs serve
```

The `studio_url()` and `studio_link()` macros in [macros.py](macros.py) already use the placeholder.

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
