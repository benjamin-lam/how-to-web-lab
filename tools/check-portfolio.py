#!/usr/bin/env python3
"""Local portfolio checks for the bilingual static demo. No extra dependencies."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "index.html": {"lang": "de", "switch": "Sprache", "self": "index.html", "other": "en/index.html", "form": True},
    "stadtteilfest.html": {"lang": "de", "switch": "Sprache", "self": "stadtteilfest.html", "other": "en/stadtteilfest.html", "form": False},
    "en/index.html": {"lang": "en", "switch": "Language", "self": "index.html", "other": "../index.html", "form": True},
    "en/stadtteilfest.html": {"lang": "en", "switch": "Language", "self": "stadtteilfest.html", "other": "../stadtteilfest.html", "form": False},
}
GERMAN_UI = ("Zum Inhalt springen", "Hauptnavigation", "Dein Name", "Demo ausprobieren")
ENGLISH_UI = ("Skip to content", "Main navigation", "Your name", "Try the demo")
FORBIDDEN_SCRIPT = ("fetch(", "XMLHttpRequest", "localStorage", "sessionStorage", "sendBeacon", "WebSocket", "navigator.sendBeacon")


class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        item = {"tag": tag, "attrs": dict(attrs)}
        self.tags.append(item)
        self.stack.append(item)

    def handle_startendtag(self, tag, attrs):
        self.tags.append({"tag": tag, "attrs": dict(attrs)})

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()


def attr(tag, name, default=None):
    return tag["attrs"].get(name, default)


def fail(errors, message):
    errors.append(message)


def check_page(rel, spec, errors):
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    doc = Doc()
    doc.feed(text)
    html = next((t for t in doc.tags if t["tag"] == "html"), None)
    if not html or attr(html, "lang") != spec["lang"]:
        fail(errors, f"{rel}: html lang must be {spec['lang']}")
    titles = [t for t in doc.tags if t["tag"] == "title"]
    if len(titles) != 1:
        fail(errors, f"{rel}: expected one title tag")
    mains = [t for t in doc.tags if t["tag"] == "main"]
    if len(mains) != 1 or attr(mains[0], "id") != "inhalt" or attr(mains[0], "tabindex") != "-1":
        fail(errors, f"{rel}: expected one focusable main#inhalt")
    skips = [t for t in doc.tags if t["tag"] == "a" and "skip-link" in attr(t, "class", "")]
    if len(skips) != 1 or attr(skips[0], "href") != "#inhalt":
        fail(errors, f"{rel}: skip link must target #inhalt")
    switches = [t for t in doc.tags if t["tag"] == "nav" and "lang-switch" in attr(t, "class", "")]
    if len(switches) != 1 or attr(switches[0], "aria-label") != spec["switch"]:
        fail(errors, f"{rel}: language switcher missing or mislabeled")
    links = [t for t in doc.tags if t["tag"] == "a" and attr(t, "hreflang") in ("de", "en")]
    hrefs = {attr(t, "hreflang"): attr(t, "href") for t in links}
    expected_de = spec["self"] if spec["lang"] == "de" else spec["other"]
    expected_en = spec["other"] if spec["lang"] == "de" else spec["self"]
    if hrefs.get("de") != expected_de or hrefs.get("en") != expected_en:
        fail(errors, f"{rel}: language links {hrefs} do not match {expected_de}/{expected_en}")
    current = [t for t in links if attr(t, "aria-current") == "true"]
    if len(current) != 1 or attr(current[0], "hreflang") != spec["lang"]:
        fail(errors, f"{rel}: current language must be marked with aria-current")
    alternates = [t for t in doc.tags if t["tag"] == "link" and attr(t, "rel") == "alternate"]
    alt = {attr(t, "hreflang"): attr(t, "href") for t in alternates}
    if alt.get("de") != expected_de or alt.get("en") != expected_en or alt.get("x-default") != expected_de:
        fail(errors, f"{rel}: hreflang alternates incomplete: {alt}")
    if 'rel="canonical"' in text or "og:" in text or "application/ld+json" in text:
        fail(errors, f"{rel}: invented canonical, Open Graph, or JSON-LD metadata")
    if spec["form"]:
        forms = [t for t in doc.tags if t["tag"] == "form"]
        if len(forms) != 1 or attr(forms[0], "method") != "dialog" or attr(forms[0], "id") != "contact-form":
            fail(errors, f"{rel}: contact form must stay a local dialog demo")
        controls = [t for t in doc.tags if t["tag"] in ("input", "textarea")]
        if len(controls) != 2 or any("name" in t["attrs"] for t in controls) or any("required" not in t["attrs"] for t in controls):
            fail(errors, f"{rel}: form controls must be required and unnamed")
        labels = {attr(t, "for") for t in doc.tags if t["tag"] == "label"}
        if labels != {"name", "message"}:
            fail(errors, f"{rel}: label association changed")
        status = [t for t in doc.tags if attr(t, "id") == "form-status"]
        if len(status) != 1 or not attr(status[0], "data-done") or attr(status[0], "role") != "status":
            fail(errors, f"{rel}: form status message is incomplete")
        if spec["lang"] == "de" and "versendet oder gespeichert" not in attr(status[0], "data-done"):
            fail(errors, f"{rel}: German status no longer says nothing was sent or stored")
        if spec["lang"] == "en" and "Nothing was sent or stored" not in attr(status[0], "data-done"):
            fail(errors, f"{rel}: English status no longer says nothing was sent or stored")
    else:
        if any(t["tag"] == "form" for t in doc.tags):
            fail(errors, f"{rel}: detail page unexpectedly gained a form")
        if 'aria-current="page"' not in text:
            fail(errors, f"{rel}: breadcrumb current page marker missing")
    preserved = {
        "index.html": ("Gute Ideen", "Arbeiten", "Hallo Nachbarschaft!", "Zwischenzeilen", "Studio Ton"),
        "stadtteilfest.html": ("Hallo Nachbarschaft!", "Arbeiten", "DIE IDEE", "Plakatidee"),
        "en/index.html": ("Good ideas", "Work", "Hallo Nachbarschaft!", "Zwischenzeilen", "Studio Ton", "HALLO"),
        "en/stadtteilfest.html": ("Hallo Nachbarschaft!", "Work", "THE IDEA", "Poster idea", "HALLO"),
    }
    for snippet in preserved[rel]:
        if snippet not in text:
            fail(errors, f"{rel}: missing preserved content: {snippet}")
    if spec["lang"] == "de" and any(snippet in text for snippet in ENGLISH_UI):
        fail(errors, f"{rel}: German page contains English UI chrome")
    if spec["lang"] == "en" and any(snippet in text for snippet in GERMAN_UI):
        fail(errors, f"{rel}: English page contains German UI chrome")


def main():
    errors = []
    for rel, spec in PAGES.items():
        if not (ROOT / rel).is_file():
            fail(errors, f"missing page {rel}")
            continue
        check_page(rel, spec, errors)
    script = (ROOT / "script.js").read_text(encoding="utf-8")
    for token in FORBIDDEN_SCRIPT:
        if token in script:
            fail(errors, f"script.js contains forbidden data path: {token}")
    if "dataset.done" not in script or "preventDefault" not in script or "form.reset" not in script:
        fail(errors, "script.js no longer blocks submit and resets locally")
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    for token in ("--ink", "--paper", "--blue", "--blue-light", "--orange", "--orange-ink"):
        if token not in css:
            fail(errors, f"design token missing: {token}")
    if errors:
        print("PORTFOLIO_CHECK_FAIL")
        print("\n".join(errors))
        return 1
    print("PORTFOLIO_CHECK_OK")
    print(f"pages={len(PAGES)} form_pages=2 language_switch=links storage=none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
