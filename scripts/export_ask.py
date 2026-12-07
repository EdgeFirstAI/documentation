"""Export processed Studio Markdown and Bedrock metadata during an opt-in build."""

import json
import os
from pathlib import Path
from urllib.parse import urljoin, urlparse

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.plugins import event_priority
from mkdocs.structure.files import Files
from mkdocs.structure.pages import Page

_export_dir: Path | None = None
_base_url = ""
_environment = ""
_version = ""


def on_config(config: MkDocsConfig) -> MkDocsConfig:
    """Validate and initialize the optional Ask Studio export."""
    global _export_dir, _base_url, _environment, _version
    directory = os.environ.get("ASK_DOCS_EXPORT_DIR", "").strip()
    _export_dir = None
    if not directory:
        return config
    _environment = os.environ.get("ASK_DOCS_ENVIRONMENT", "test").strip()
    _base_url = os.environ.get("ASK_DOCS_BASE_URL", "").strip()
    _version = os.environ.get("ASK_DOCS_VERSION", "").strip()
    parsed = urlparse(_base_url)
    if parsed.scheme != "https" or parsed.netloc != "doc.edgefirst.ai":
        raise ValueError("ASK_DOCS_BASE_URL must be an HTTPS doc.edgefirst.ai URL")
    if not _environment:
        raise ValueError("ASK_DOCS_ENVIRONMENT is required")
    _base_url = _base_url.rstrip("/") + "/"
    destination = Path(directory).resolve()
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("ASK_DOCS_EXPORT_DIR must be empty before building")
    destination.mkdir(parents=True, exist_ok=True)
    _export_dir = destination
    return config


@event_priority(-100)
def on_page_markdown(
    markdown: str, page: Page, config: MkDocsConfig, files: Files
) -> str:
    """Export Studio pages after include and macro processing."""
    if _export_dir is None or not page.file.src_uri.startswith("studio/"):
        return markdown
    destination = _export_dir / page.file.src_uri
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(markdown, encoding="utf-8")
    attributes = {
        "product": "studio",
        "environment": _environment,
        "title": str(page.title or page.file.name),
        "source_url": urljoin(_base_url, page.url),
    }
    if _version:
        attributes["docs_version"] = _version
    metadata = destination.with_name(destination.name + ".metadata.json")
    metadata.write_text(
        json.dumps({"metadataAttributes": attributes}, ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8",
    )
    return markdown