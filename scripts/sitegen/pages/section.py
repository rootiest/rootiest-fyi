# Copyright (C) 2026 Chris Laprade (chris@rootiest.com)
# SPDX-License-Identifier: AGPL-3.0-or-later
"""The privacy notices: a section of the hub at site/privacy/, built from content/privacy/."""
import re
from html import escape

from .. import config
from ..guide.fragments import read_guide
from ..html.footer import footer
from ..html.head import head
from ..html.header import header
from .guide import _nav

H1 = re.compile(r"<h1[\s>]", re.I)


def build(content=None):
    """
    SYNOPSIS
        build(content=None) -> {path: html}
    DESCRIPTION
        Build the privacy notices from the fragments in CONTENT
        (config.PRIVACY_CONTENT by default): index.html becomes
        privacy/index.html, <slug>.html becomes privacy/<slug>/index.html.
        Unlike the mail guide the section lives on the hub only: each page
        gets the hub's header, the Rootiest Docs app manifest, the list of
        every notice (by order, under its nav name) beside it, the fragment
        (with an <h1> from its title unless it has its own) and the footer.
        There are no previous/next links: the notices are not read in order.
        Every link the layout adds is relative. Returns {} when there is no
        content.
    EXAMPLE
        pages = section.build()
    """
    pages = read_guide(content or config.PRIVACY_CONTENT)
    out = {}
    for page in pages:
        hub = "../" * (page.depth + 1)
        body = page.body
        if not H1.search(body):
            body = f"<h1>{escape(page.title)}</h1>\n{body}"
        title = f"{page.title} - {config.HUB_TITLE}"
        url = f"{config.HUB_URL}/{config.PRIVACY_DIR}/{page.path}"
        html = (head(title, page.description, url, hub, config.HUB_IMAGE, config.HUB_IMAGE_ALT, config.HUB_TITLE,
                     manifest=hub + "manifest.webmanifest", app_name=config.HUB_APP_NAME)
                + header(config.HUB_TITLE, hub, hub + "favicon.svg", [(hub, "All docs")] + config.NAV[1:])
                + '\n  <div class="wrap guide-layout">\n'
                + _nav(pages, page, config.PRIVACY_TITLE, "Privacy notices")
                + f'      <main id="main" class="guide">\n{body}      </main>\n'
                + "  </div>\n\n"
                + footer())
        out[f"{config.PRIVACY_DIR}/{page.out}"] = html
    return out
