"""Keyboard and swipe behavior for the gallery. Runs in the browser."""

import reflex as rx
from reflex_base.utils.imports import ImportVar
from reflex_base.vars import VarData
from reflex_base.vars.base import Var

_EFFECT = """
useEffect(() => {
  if (window.__cedarwharfGallery) return undefined;
  window.__cedarwharfGallery = true;
  const bindSwipe = (id, prevId, nextId) => {
    const el = document.getElementById(id);
    if (!el || el.dataset.swipeBound) return;
    el.dataset.swipeBound = "1";
    let startX = null;
    el.addEventListener("touchstart", (event) => {
      startX = event.changedTouches[0].clientX;
    }, {passive: true});
    el.addEventListener("touchend", (event) => {
      if (startX == null) return;
      const delta = event.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(delta) < 48) return;
      el.dataset.suppressClick = "1";
      const target = document.getElementById(delta > 0 ? prevId : nextId);
      if (target) target.click();
    }, {passive: true});
    el.addEventListener("click", (event) => {
      if (el.dataset.suppressClick !== "1") return;
      event.preventDefault();
      event.stopPropagation();
      el.dataset.suppressClick = "0";
    }, true);
  };
  const arm = () => {
    bindSwipe("gallery-stage", "gallery-prev", "gallery-next");
    bindSwipe("lightbox-stage", "lightbox-prev", "lightbox-next");
  };
  arm();
  const onKey = (event) => {
    if (!document.getElementById("lightbox-close")) return;
    if (event.key === "Escape") document.getElementById("lightbox-close").click();
    if (event.key === "ArrowLeft") document.getElementById("lightbox-prev").click();
    if (event.key === "ArrowRight") document.getElementById("lightbox-next").click();
  };
  document.addEventListener("keydown", onKey);
  const observer = new MutationObserver(arm);
  observer.observe(document.body, {childList: true, subtree: true});
  return () => {
    document.removeEventListener("keydown", onKey);
    observer.disconnect();
    window.__cedarwharfGallery = false;
  };
}, [])
"""


def bind_keys() -> rx.Component:
    marker = Var(
        _js_expr="null",
        _var_data=VarData(
            hooks={_EFFECT: None},
            imports={"react": [ImportVar(tag="useEffect")]},
        ),
    )
    return rx.el.div(marker, hidden=True)
