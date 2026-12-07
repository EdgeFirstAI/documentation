# EdgeFirst Documentation

The EdgeFirst Documentation provides tutorials and information related to EdgeFirst Studio, Middleware, and Platforms.

# Deployment

## MkDocs
Follow these steps for deploying the documentation locally on your machine.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run the server. `uv run` creates `.venv` from `uv.lock` on first use, with the Python version in `.python-version`.

`uv run properdocs serve`

You should now be able to see the documentation on your browser by visiting this link `http://localhost:8000/`.

For faster local iteration while editing content, use the dirty rebuild mode:

```sh
uv run properdocs serve --dirty
```

This rebuilds only the files that changed instead of rebuilding the full site each time, which is noticeably faster for this documentation set.

## Mike

**Alternatively**, use `mike` which is typically used for extra verification that the links are not broken.

`uv run mike deploy -r <git branch> <version> <alias>` [Example: `uv run mike deploy -r DE-1941-doc-fixes v1.0 testing-v1.0`]

`uv run mike set-default <version>` [Example: `uv run mike set-default v1.0`]

Once deployed, run `uv run mike serve` and access the documentation in this link `http://localhost:8000/v1.0/`.

This will create a local branch for the documentation that will show like the following below.

![Local Deployed Documentation](docs/assets/mike-deploy-local.jpg)

To delete the local branches that's created, run `uv run mike delete <identifier>` [Example: `uv run mike delete DE-1941-doc-fixes`]

More information for using `mike` can be found [here](https://github.com/jimporter/mike?tab=readme-ov-file#building-your-docs).

## Spell Check

Run a spell checker on the documentation using `uv run properdocs build -s`. The `build` workflow runs the same strict build on every pull request.

## Markdown Lint

Lint the documentation Markdown using:

```sh
npx --yes markdownlint-cli2 "docs/**/*.md"
```

This checks every Markdown file under `docs/` against the rules in `.markdownlint-cli2.yaml`, which `markdownlint-cli2` discovers automatically. It catches style and formatting issues such as missing blank lines around headings, lists, and code fences, trailing whitespace, and missing code-fence languages. CI runs the same command in the `Lint Markdown` step of `.github/workflows/publish.yml`, but that step is intentionally non-blocking (`|| true` with `continue-on-error: true`), so lint findings are reported without failing the build. Running it locally keeps the docs consistent and surfaces issues the pipeline will not block on.

## Discrete Documentations

Discrete documentations allow a single doc file to appear in multiple locations.  The doc file needs to be maintained once and the changes will be propagated in all pages that contains the doc file. All discrete documentations are placed under the directory `/discrete`.  The syntax for adding the contents of the discrete doc in another doc is provided below.

Example: `{% include-markdown "discrete/workflows/web.md" %}`

## Ask Studio Knowledge Base Export

The `publish-ask` GitHub Actions workflow exports Studio documentation from either
`test` or `DE-3223-ask-studio` to `s3://edgefirst-studio-docs/studio-ask/test/`.
Run it manually with either branch selected, or push a change to the documented
source/build files on either branch. Other branches are skipped. Both branches
publish to the same prefix, so the most recent successful upload replaces it.

The opt-in MkDocs hook in `scripts/export_ask.py` runs after Markdown include and
macro processing. It exports only built pages under `docs/studio/`, preserving
their source paths and generating Bedrock companion metadata. Assets and raw
`docs/discrete/` fragments are not uploaded separately. Text and image captions
are included, but this export does not analyze screenshot pixels.

Example objects:

```text
studio-ask/test/studio/home.md
studio-ask/test/studio/home.md.metadata.json
```

Metadata contains `product=studio`, `environment=test`, the page title,
`source_url` derived from MkDocs' actual page URL under
`https://doc.edgefirst.ai/test/`, and `docs_version` set to the source commit SHA.
The backend may leave its optional documentation-version filter empty, or use
that SHA when pinning a specific ingestion. No metadata files are maintained
manually in the source tree. S3 prefixes are created automatically by uploads.

Configure repository variable `ASK_DOCS_AWS_ROLE_ARN` with an IAM role trusted
for GitHub OIDC. Its trust policy should limit the subject to
`repo:EdgeFirstAI/documentation:ref:refs/heads/test` and
`repo:EdgeFirstAI/documentation:ref:refs/heads/DE-3223-ask-studio`, with audience
`sts.amazonaws.com`.
Do not use long-lived AWS access keys. The workflow checks account 181209143453.

The role requires `s3:ListBucket` on `arn:aws:s3:::edgefirst-studio-docs`, restricted
to prefix `studio-ask/test/*`, and `s3:PutObject` / `s3:DeleteObject` on
`arn:aws:s3:::edgefirst-studio-docs/studio-ask/test/*`. Add applicable KMS permissions
if bucket encryption requires a customer-managed key. The separate Bedrock
Knowledge Base role needs read access to this prefix.

The S3 sync removes obsolete objects ONLY inside `studio-ask/test/`; reserve this
prefix exclusively for this export. It does not touch other bucket prefixes.
After upload, sync the Bedrock data source configured to read this prefix. This
workflow does not start Bedrock ingestion because no Knowledge Base/data-source
IDs have been configured. The existing GitHub Pages publication workflow remains
unchanged; ensure the matching `test` site publication succeeds as well.

Local export (use a new or empty output directory):

```sh
ASK_DOCS_EXPORT_DIR=.ask-export \
ASK_DOCS_ENVIRONMENT=test \
ASK_DOCS_BASE_URL=https://doc.edgefirst.ai/test/ \
ASK_DOCS_VERSION=$(git rev-parse HEAD) \
uv run --locked properdocs build --strict
```

Without `ASK_DOCS_EXPORT_DIR`, the hook does nothing and ordinary builds retain
their existing behavior.

# Conventions

Follow these conventions when working on the documentation.

1. Filenames should be lower case. Avoid a name like "Projects" for files and directories for example.
2. Keep images in an `assets` folder for better organization.
3. Use well descriptive names for the images. Avoid a name like "image-1" for example.
4. Either keep assets as a sub-folder to where the documentation using these assets lives, or a sub-folder of the root assets with the same hierarchy (former is currently being followed).
5. Do NOT use screenshots from private customer data in the documentation. We should be using our own custom datasets. Exception would be documentation for a specific dataset such as COCO.
6. Avoid any unused images in the assets folder. Any unused images should be removed.
7. Typically images are rendered by using the macro `figure()` with a caption and center alignment as shown. This will also expose the image path to show via mouse hover as explained in point 8.

    ```
    {{ figure("/studio/assets/user/signup-page.jpg", "Create a New Account") }}
    ```

    Otherwise, standalone images with no captions or center alignment can either use the `img()` macro or the `![Alt Text](/path/to/image.jpg)` syntax.

    ```
    {{ img("/studio/assets/user/signup-page.jpg", "Create a New Account") }}
    ```

8. For production set `show_image_paths: false` under mkdocs.yml `extra: `. This will prevent the image path from being shown upon mouse hover in the docs which is used mostly for development process to ease the replacement of images.
9. The site [remove.bg](https://www.remove.bg/) was used to remove the background from the platform screenshots.
10. [Greenshot software](https://getgreenshot.org/) was used to take screenshots and image annotations in this documentation.
11. For deployment across different stages (test/stage/saas) ensure the following links are updated under [macros.py](macros.py).

    ```python
    studio_urls = {
        "studio": "https://test.edgefirst.studio/",
        "signup": "https://test.edgefirst.studio/signup",
        "login": "https://test.edgefirst.studio/login",
        "price": "https://test.edgefirst.studio/price",
    }
    ```

    The syntax for using these links in the documentation is as follows `{{ studio_link("text", "key") }}`

    ```
    {{ studio_link("EdgeFirst Studio") }}
    {{ studio_link("sign up", "signup") }}
    {{ studio_link("login", "login") }}
    {{ studio_link("price", "price") }}
    {{ studio_link("Public Project", "project") }}
    ```

# Reusable Components

Reusable UI components are defined in [docs/stylesheets/components.css](docs/stylesheets/components.css) and registered under `extra_css` in [mkdocs.yml](mkdocs.yml). They can be used anywhere in the documentation, including page content, headings, and navigation titles in `.nav.yml`.

## Badge

The `ef-badge` is a small pill label with a periodic shine sweep, useful for flagging new, beta, or preview features. Drop a `<span>` with the `ef-badge` class anywhere inline:

```html
<span class="ef-badge">New</span>
```

Color variants are available by adding a modifier class (the default is gold):

```html
<span class="ef-badge ef-badge--teal">Beta</span>
<span class="ef-badge ef-badge--navy">Preview</span>
```

Notes:

- The badge is sized in `em`, so it scales with the surrounding text and can follow a word or heading.
- For navigation titles in `.nav.yml`, wrap the entry in single quotes so the embedded HTML parses correctly, for example `'Profiler <span class="ef-badge">New</span>': profiler`.
- The shine animation is automatically disabled for users who have enabled the `prefers-reduced-motion` accessibility setting.