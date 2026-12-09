"""Quote form state for the preview.

Submitting checks the fields and shows a confirmation. The values are not
stored, emailed, or written to a database.
"""

import re

import reflex as rx

from cedarwharf.copy import BUDGETS, GALLERY, PROJECT_TYPES, THANKS, TIMELINES

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _text(value: object) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _join(items: list[str]) -> str:
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return ", ".join(items[:-1]) + ", and " + items[-1]


class SiteState(rx.State):
    """Nav, quote confirmation, and the Previous Work gallery."""

    menu_open: bool = False
    submitted: bool = False
    error: str = ""
    thanks: str = ""
    gallery_index: int = 0
    gallery_caption: str = GALLERY[0]["caption"]
    gallery_count: str = f"1 / {len(GALLERY)}"
    lightbox_open: bool = False

    def _sync_gallery(self):
        photo = GALLERY[self.gallery_index]
        self.gallery_caption = photo["caption"]
        self.gallery_count = f"{self.gallery_index + 1} / {len(GALLERY)}"

    def gallery_prev(self):
        self.gallery_index = (self.gallery_index - 1) % len(GALLERY)
        self._sync_gallery()

    def gallery_next(self):
        self.gallery_index = (self.gallery_index + 1) % len(GALLERY)
        self._sync_gallery()

    def show_photo(self, index: int):
        self.gallery_index = int(index) % len(GALLERY)
        self._sync_gallery()

    def open_lightbox(self):
        self.lightbox_open = True

    def close_lightbox(self):
        self.lightbox_open = False

    def toggle_menu(self):
        self.menu_open = not self.menu_open

    def close_menu(self):
        self.menu_open = False

    def reset_quote(self):
        self.submitted = False
        self.error = ""
        self.thanks = ""

    def submit_quote(self, form_data: dict):
        """Validate the demo form and drop the payload."""
        name = _text(form_data.get("name"))
        phone = _text(form_data.get("phone"))
        email = _text(form_data.get("email"))
        project_type = _text(form_data.get("project_type"))
        neighborhood = _text(form_data.get("neighborhood"))
        budget = _text(form_data.get("budget"))
        timeline = _text(form_data.get("timeline"))
        description = _text(form_data.get("description"))

        problems: list[str] = []
        if len(name) < 2:
            problems.append("your name")
        if len(re.sub(r"\D", "", phone)) < 7:
            problems.append("a phone number")
        if not _EMAIL.match(email):
            problems.append("a valid email")
        if project_type not in PROJECT_TYPES:
            problems.append("a project type")
        if len(neighborhood) < 2:
            problems.append("the address or neighborhood")
        if budget not in BUDGETS:
            problems.append("a budget range")
        if timeline not in TIMELINES:
            problems.append("a timeline")
        if len(description) < 8:
            problems.append("a short description of the work")

        if problems:
            self.submitted = False
            self.thanks = ""
            self.error = "Add " + _join(problems) + "."
            return

        first = name.split()[0][:40]
        self.error = ""
        self.thanks = THANKS.format(name=first)
        self.submitted = True
