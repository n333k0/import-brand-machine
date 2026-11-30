#!/usr/bin/env python3
"""Link check for the whole site, as GitHub Pages would serve it.

    python3 hub/check_links.py            crawl from index.html
    python3 hub/check_links.py -v         also list every page crawled

Starts at index.html and follows every local link to another .html page. On each page
(and in each local stylesheet it loads) it resolves href, src, poster, srcset, data-src
and CSS url() to a file on disk. Matching is case-sensitive, like on GitHub Pages, even
though macOS would forgive the difference. Paths listed in hub/data.js and hub/site.js
are checked too, because the galleries and menus are built from them.

Reported apart, not as errors:
  pending   links carrying data-page whose page hub/site.js marks as not built yet
            ("en construcción" on the hub)
  anchors   #fragments that have no matching id in the target page

Exit code 1 when something is broken.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
START = "index.html"
URL_ATTRS = ("href", "src", "poster", "data-src")
SKIP = ("http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:", "blob:", "about:", "sms:", "whatsapp:")
CSS_URL = re.compile(r"url\(\s*(['\"]?)([^'\")]+)\1\s*\)")
IGNORED_DIRS = {".git", "_work", "__pycache__", "node_modules"}


def exact(path: Path):
    """True when path exists with exactly this spelling, component by component."""
    try:
        parts = path.resolve().relative_to(ROOT).parts
    except ValueError:
        return False
    cur = ROOT
    for part in parts:
        try:
            names = os.listdir(cur)
        except (NotADirectoryError, FileNotFoundError):
            return False
        if part not in names:
            return False
        cur = cur / part
    return True


def wrong_case(path: Path) -> bool:
    return path.exists() and not exact(path)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []          # (url, attr, is_pending_candidate, data_page)
        self.ids = set()
        self.css = []           # inline <style> blocks
        self.base = None
        self._style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "base" and a.get("href"):
            self.base = a["href"]
        if tag == "style":
            self._style = True
        page = a.get("data-page")
        for k in URL_ATTRS:
            if a.get(k):
                self.refs.append((a[k].strip(), f"{tag}[{k}]", page))
        if a.get("srcset"):
            for part in a["srcset"].split(","):
                u = part.strip().split(" ")[0]
                if u:
                    self.refs.append((u, f"{tag}[srcset]", page))
        if a.get("style"):
            for _, u in CSS_URL.findall(a["style"]):
                self.refs.append((u.strip(), f"{tag}[style url()]", page))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "style":
            self._style = False

    def handle_data(self, data):
        if self._style:
            self.css.append(data)


def load_site():
    f = ROOT / "hub" / "site.js"
    if not f.exists():
        return {}
    s = f.read_text(encoding="utf-8")
    try:
        return json.loads(s[s.index("{"): s.rindex("}") + 1])
    except Exception:
        return {}


def main():
    verbose = "-v" in sys.argv
    site = load_site()
    not_built = {p["id"] for p in site.get("pages", []) if not p.get("exists")}

    queue, seen = [START], set()
    pages = {}                       # rel path -> Page
    broken, pending, anchors, casing, rooted = [], [], [], [], []
    css_seen = set()
    checked = 0
    want_anchor = []                 # (from, target rel, fragment)

    def resolve(from_file: Path, url: str):
        """-> (target Path or None, fragment). None = not a local file reference."""
        if not url or url.startswith("#"):
            return None, url[1:] if url else ""
        low = url.lower()
        if low.startswith(SKIP):
            return None, ""
        parts = urlsplit(url)
        if parts.scheme or parts.netloc:
            return None, ""
        path = unquote(parts.path)
        if not path:
            return None, parts.fragment
        target = (ROOT / path.lstrip("/")) if path.startswith("/") else (from_file.parent / path)
        target = Path(os.path.normpath(target))
        if path.endswith("/") or target.is_dir():
            target = target / "index.html"
        return target, parts.fragment

    def check(from_rel: str, url: str, kind: str, page_id=None):
        nonlocal checked
        src = ROOT / from_rel
        target, frag = resolve(src, url)
        if target is None:
            if url.startswith("#") and len(url) > 1:
                want_anchor.append((from_rel, from_rel, url[1:]))
            return None
        checked += 1
        if urlsplit(url).path.startswith("/"):
            rooted.append((from_rel, url, kind))      # breaks under /import-brand-machine/
        try:
            rel = target.relative_to(ROOT).as_posix()
        except ValueError:
            broken.append((from_rel, url, kind, "points outside the site"))
            return None
        if exact(target) and target.is_file():
            if frag and rel.endswith(".html"):
                want_anchor.append((from_rel, rel, frag))
            return rel
        if page_id and page_id in not_built:
            pending.append((from_rel, url, page_id))
        elif wrong_case(target):
            casing.append((from_rel, url, kind))
        else:
            broken.append((from_rel, url, kind, "file not found"))
        return None

    def check_css(css_rel: str):
        if css_rel in css_seen:
            return
        css_seen.add(css_rel)
        text = (ROOT / css_rel).read_text(encoding="utf-8", errors="ignore")
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        for _, u in CSS_URL.findall(text):
            check(css_rel, u.strip(), "css url()")
        for u in re.findall(r"@import\s+['\"]([^'\"]+)['\"]", text):
            t = check(css_rel, u, "css @import")
            if t and t.endswith(".css"):
                check_css(t)

    while queue:
        rel = queue.pop(0)
        if rel in seen:
            continue
        seen.add(rel)
        f = ROOT / rel
        if any(part in IGNORED_DIRS for part in Path(rel).parts):
            continue
        p = Page()
        try:
            p.feed(f.read_text(encoding="utf-8", errors="ignore"))
        except Exception as e:
            broken.append((rel, rel, "page", f"could not parse: {e}"))
            continue
        pages[rel] = p
        for css in p.css:
            for _, u in CSS_URL.findall(re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
                check(rel, u.strip(), "style url()")
        for url, kind, page_id in p.refs:
            t = check(rel, url, kind, page_id)
            if not t:
                continue
            if t.endswith((".html", ".htm")) and t not in seen:
                queue.append(t)
            elif t.endswith(".css"):
                check_css(t)

    # paths the hub builds its galleries and menus from
    for name in ("data.js", "site.js"):
        f = ROOT / "hub" / name
        if not f.exists():
            continue
        s = f.read_text(encoding="utf-8")
        try:
            data = json.loads(s[s.index("{"): s.rindex("}") + 1])
        except Exception:
            broken.append((f"hub/{name}", "", "json", "could not parse"))
            continue

        def walk(o, entry=None):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("src", "thumb", "poster") and isinstance(v, str):
                        check("index.html", v, f"hub/{name} {k}")
                    elif k == "href" and isinstance(v, str):
                        if o.get("exists") is False:
                            continue
                        t = check("index.html", v, f"hub/{name} href")
                        if t and t.endswith(".html") and t not in seen:
                            queue.append(t)
                    else:
                        walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)

    # pages only reachable through the menu data: crawl them as well
    while queue:
        rel = queue.pop(0)
        if rel in seen:
            continue
        seen.add(rel)
        p = Page()
        p.feed((ROOT / rel).read_text(encoding="utf-8", errors="ignore"))
        pages[rel] = p
        for url, kind, page_id in p.refs:
            t = check(rel, url, kind, page_id)
            if t and t.endswith(".html") and t not in seen:
                queue.append(t)
            elif t and t.endswith(".css"):
                check_css(t)

    for from_rel, target_rel, frag in want_anchor:
        tp = pages.get(target_rel)
        if tp is not None and unquote(frag) not in tp.ids and frag not in ("top", ""):
            anchors.append((from_rel, f"{target_rel}#{frag}"))

    # html files on disk nobody links to
    on_disk = set()
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in IGNORED_DIRS and d != "versions"]
        for n in fn:
            if n.endswith(".html"):
                on_disk.add((Path(dp) / n).relative_to(ROOT).as_posix())
    orphans = sorted(on_disk - set(pages))

    def uniq(rows):
        out, s = [], set()
        for r in rows:
            if r not in s:
                s.add(r)
                out.append(r)
        return out
    broken, pending, anchors, casing, rooted = map(uniq, (broken, pending, anchors, casing, rooted))

    print(f"pages crawled      {len(pages)}")
    print(f"stylesheets read   {len(css_seen)}")
    print(f"local links checked {checked}")
    print(f"broken             {len(broken)}")
    print(f"wrong letter case  {len(casing)}")
    print(f"root-absolute (/…) {len(rooted)}")
    print(f"missing #anchors   {len(anchors)}")
    print(f"pending pages      {len({p[2] for p in pending})}  (en construcción)")
    print(f"unlinked html      {len(orphans)}")
    if verbose:
        print("\nPAGES")
        for r in sorted(pages):
            print("  " + r)
    if broken:
        print("\nBROKEN  (owner file → link)")
        for src, url, kind, why in sorted(broken):
            print(f"  {src}  →  {url}   [{kind}: {why}]")
    if casing:
        print("\nWRONG CASE  (works on a Mac, 404 on GitHub Pages)")
        for src, url, kind in sorted(casing):
            print(f"  {src}  →  {url}   [{kind}]")
    if rooted:
        print("\nROOT-ABSOLUTE  (resolve to the domain root, so they 404 under /import-brand-machine/)")
        for src, url, kind in sorted(rooted):
            print(f"  {src}  →  {url}   [{kind}]")
    if anchors:
        print("\nMISSING ANCHORS")
        for src, url in sorted(anchors):
            print(f"  {src}  →  {url}")
    if pending:
        print("\nPENDING  (the hub shows these as en construcción)")
        for pid in sorted({p[2] for p in pending}):
            print("  " + pid + "  →  " + next(p[1] for p in pending if p[2] == pid))
    if orphans:
        print("\nUNLINKED HTML  (on disk, not reachable from index.html)")
        for r in orphans:
            print("  " + r)
    sys.exit(1 if (broken or casing or rooted) else 0)


if __name__ == "__main__":
    main()
