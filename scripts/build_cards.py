#!/usr/bin/env python3
"""Build the "Featured projects" cards as SVG files.

GitHub READMEs can't use CSS, so each card is drawn as an SVG image.
SVGs shown through <img> can't load other files, so each PNG icon is
embedded inside the SVG as base64. Re-run this after changing cards.json
or replacing an icon:

    python3 scripts/build_cards.py
"""
import base64
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "cards"

W, H = 480, 72
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MAX_DESC_CHARS = 64  # descriptions longer than this are cut with "…"

# External-link arrow, same look as GitHub's octicon
LINK_ICON = (
    '<g transform="translate({x},{y})" fill="none" stroke="#9198a1" '
    'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M7 2H3.5A1.5 1.5 0 0 0 2 3.5v9A1.5 1.5 0 0 0 3.5 14h9a1.5 1.5 0 0 0 1.5-1.5V9"/>'
    '<path d="M10 2h4v4M14 2 7.5 8.5"/></g>'
)


def icon_markup(card: dict) -> str:
    path = ROOT / card.get("icon", "")
    if card.get("icon") and path.is_file():
        data = base64.b64encode(path.read_bytes()).decode()
        return (
            f'<image x="18" y="16" width="40" height="40" '
            f'href="data:image/png;base64,{data}" style="image-rendering:pixelated"/>'
        )
    # No icon yet: show an emoji so the card still looks fine
    return (
        f'<text x="38" y="46" font-size="28" text-anchor="middle">'
        f'{escape(card.get("fallback", "📦"))}</text>'
    )


def build(card: dict) -> str:
    desc = card["description"]
    if len(desc) > MAX_DESC_CHARS:
        desc = desc[: MAX_DESC_CHARS - 1].rstrip() + "…"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="6" fill="#0d1117" stroke="#3d444d"/>
  {icon_markup(card)}
  <text x="72" y="31" font-family="{FONT}" font-size="17" font-weight="600" fill="#4493f8">{escape(card["title"])}</text>
  <text x="72" y="52" font-family="{FONT}" font-size="13" fill="#9198a1">{escape(desc)}</text>
  {LINK_ICON.format(x=W - 30, y=14)}
</svg>
"""


def main() -> None:
    cards = json.loads((ROOT / "cards.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    for card in cards:
        out = OUT / f"{card['slug']}.svg"
        out.write_text(build(card), encoding="utf-8")
        has_icon = (ROOT / card.get("icon", "")).is_file() if card.get("icon") else False
        print(f"wrote {out.relative_to(ROOT)}  ({'icon' if has_icon else 'emoji fallback'})")


if __name__ == "__main__":
    main()
