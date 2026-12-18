"""Point EdgeFirst Studio links at the instance the site is built for.

Pages write the placeholder host ``instance.edgefirst.studio``. The build
replaces it with the host selected by the ``STUDIO_INSTANCE`` environment
variable (``test``, ``stage`` or ``saas``; ``test`` when unset).

Literal hosts are left as written. A hyperlink to ``test.edgefirst.studio`` or
``stage.edgefirst.studio`` is reported as a warning, which fails a strict
build, unless the page sets ``studio_literal_links: true`` in its front matter.
"""

import os
import re

from properdocs.exceptions import PluginError
from properdocs.plugins import get_plugin_logger

PLACEHOLDER = "instance.edgefirst.studio"

HOSTS = {
    "test": "test.edgefirst.studio",
    "stage": "stage.edgefirst.studio",
    "saas": "edgefirst.studio",
}

LITERAL_LINK = re.compile(
    r"""href=["']https?://((?:test|stage)\.edgefirst\.studio)\b"""
)

log = get_plugin_logger(__name__)

_host = HOSTS["test"]


def on_config(config):
    global _host
    instance = os.environ.get("STUDIO_INSTANCE", "test")
    if instance not in HOSTS:
        raise PluginError(
            f"STUDIO_INSTANCE={instance!r} is not one of: {', '.join(HOSTS)}"
        )
    _host = HOSTS[instance]
    log.info("Studio links point to %s", _host)


def on_page_content(html, page, **kwargs):
    if not page.meta.get("studio_literal_links", False):
        for host in sorted(set(LITERAL_LINK.findall(html))):
            log.warning(
                "%s links to %s; use %s instead",
                page.file.src_uri,
                host,
                PLACEHOLDER,
            )
    return html.replace(PLACEHOLDER, _host)


def on_post_page(output, **kwargs):
    return output.replace(PLACEHOLDER, _host)


def on_post_template(output_content, **kwargs):
    return output_content.replace(PLACEHOLDER, _host)
