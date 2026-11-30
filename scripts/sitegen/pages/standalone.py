# Copyright (C) 2026 Chris Laprade (chris@rootiest.com)
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Single pages on the hub: site/<slug>/index.html, built from content/pages/<slug>.html."""
import re
from html import escape
from pathlib import Path

from .. import config
from ..guide.fragments import FragmentError, read_fragment
from ..html.footer import footer
from ..html.head import head
from ..html.header import header

H1 = re.compile(r"<h1[\s>]", re.I)
H2 = re.compile(r'<h2 id="([^"]+)">(.*?)</h2>', re.S)
IMG = re.compile(r"<img\b[^>]*>\s*", re.I)
# Folders the hub already uses: a page with one of these names would overwrite them.
RESERVED = {config.GUIDE_DIR, config.GO_DIR, config.PRIVACY_DIR, "assets", "icons"}


def _toc(body):
    """The page's contents, from its <h2 id> headings, as a list beside it."""
    # a heading's text only: an icon beside it (the apps page) would be out of place in the list
    items = "\n".join(f'          <li><a href="#{i}">{IMG.sub("", t)}</a></li>' for i, t in H2.findall(body))
    return f"""      <nav class="guide-nav" aria-label="Contents">
        <h2>Contents</h2>
        <ol>
{items}
        </ol>
      </nav>
"""


def read_pages(folder):
    """
    SYNOPSIS
        read_pages(folder) -> [Fragment]
    DESCRIPTION
        Read every *.html fragment in FOLDER, with the same header comments as
        a guide page (title, description, order). There is no landing page:
        index.html is refused, and so is a name the hub already uses for a
        folder. Returns [] when FOLDER does not exist.
    EXAMPLE
        pages = read_pages(Path("content/pages"))
    """
    folder = Path(folder)
    if not folder.is_dir():
        return []
    pages = []
    for p in sorted(folder.glob("*.html")):
        if p.name == "index.html":
            raise FragmentError(f"{p}: a hub page needs its own name; index.html is the hub itself")
        page = read_fragment(p)
        if page.slug in RESERVED:
            raise FragmentError(f"{p}: '{page.slug}' is already a folder on the hub, pick another name")
        pages.append(page)
    pages.sort(key=lambda p: (p.order, p.title.lower()))
    return pages


def build(content=None):
    """
    SYNOPSIS
        build(content=None) -> {path: html}
    DESCRIPTION
        Build one page per fragment in CONTENT (config.PAGES_CONTENT by
        default): <slug>.html becomes <slug>/index.html on the hub, with the
        hub's header and footer, the fragment (with an <h1> from its title
        unless it has its own) and the Rootiest Docs app manifest. A page
        with <!-- toc: yes --> lists its <h2 id> headings beside it. Links
        the layout adds are relative, one folder up.
    EXAMPLE
        pages = standalone.build()
    """
    out = {}
    for page in read_pages(content or config.PAGES_CONTENT):
        body = page.body
        if not H1.search(body):
            body = f"<h1>{escape(page.title)}</h1>\n{body}"
        html = (head(f"{page.title} - {config.HUB_TITLE}", page.description, f"{config.HUB_URL}/{page.slug}/",
                     "../", config.HUB_IMAGE, config.HUB_IMAGE_ALT, config.HUB_TITLE,
                     manifest="../manifest.webmanifest", app_name=config.HUB_APP_NAME)
                + header(config.HUB_TITLE, "../", "../favicon.svg", [("../", "All docs")] + config.NAV[1:])
                + (f'\n  <div class="wrap guide-layout">\n{_toc(body)}' if page.toc else '\n  <div class="wrap page-layout">\n')
                + f'      <main id="main" class="guide">\n{body}      </main>\n  </div>\n\n'
                + footer())
        out[f"{page.slug}/index.html"] = html
    return out
