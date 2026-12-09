"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.page import index


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    display = rx.asset("fonts/big-shoulders-display.woff2")
    reader = rx.asset("fonts/newsreader.woff2")
    reader_italic = rx.asset("fonts/newsreader-italic.woff2")
    return f"""
:root {{
  --site-photo: url("{photo}");
}}
@font-face {{
  font-family: "Big Shoulders Display";
  font-style: normal;
  font-weight: 100 900;
  font-display: swap;
  src: url("{display}") format("woff2");
}}
@font-face {{
  font-family: "Newsreader";
  font-style: normal;
  font-weight: 200 800;
  font-display: swap;
  src: url("{reader}") format("woff2");
}}
@font-face {{
  font-family: "Newsreader";
  font-style: italic;
  font-weight: 400;
  font-display: swap;
  src: url("{reader_italic}") format("woff2");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#5B21B6"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

app.add_page(
    index,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=(
        "Preview site for Cedarwharf Construction, a fictional Seattle general "
        "contractor. Remodels, additions, decks, and small commercial work."
    ),
)
