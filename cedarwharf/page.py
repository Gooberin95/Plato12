"""Single scrolling page for the Cedarwharf preview.

Editorial layout: a fixed left rail on desktop, a top bar on small screens,
a left-aligned cover, a numbered service list, a full-bleed gallery, and a
two-column quote close.
"""

import reflex as rx

from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FACTS,
    FORM_NOTE,
    FOOTER_NOTE,
    GALLERY,
    HERO,
    NEIGHBORHOODS,
    PROJECT_TYPES,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
    TIMELINES,
)
from cedarwharf.keys import bind_keys
from cedarwharf.mode import STATIC

if STATIC:
    from cedarwharf.browser import (
        CLIENT_VARS,
        caption,
        close_lightbox,
        close_menu,
        count_label,
        gallery_index,
        gallery_next,
        gallery_prev,
        lightbox_open,
        menu_open,
        open_lightbox,
        quote_error,
        quote_submitted,
        quote_thanks,
        reset_quote,
        show_photo,
        submit_quote,
        toggle_menu,
    )
else:
    from cedarwharf.state import SiteState

    CLIENT_VARS = ()
    menu_open = SiteState.menu_open
    toggle_menu = SiteState.toggle_menu
    close_menu = SiteState.close_menu
    gallery_index = SiteState.gallery_index
    gallery_prev = SiteState.gallery_prev
    gallery_next = SiteState.gallery_next
    lightbox_open = SiteState.lightbox_open
    open_lightbox = SiteState.open_lightbox
    close_lightbox = SiteState.close_lightbox
    quote_submitted = SiteState.submitted
    quote_error = SiteState.error
    quote_thanks = SiteState.thanks
    reset_quote = SiteState.reset_quote
    submit_quote = SiteState.submit_quote
    show_photo = SiteState.show_photo
    caption = SiteState.gallery_caption
    count_label = SiteState.gallery_count


def _photo(photo: dict) -> str:
    return rx.asset(photo["file"])


def _menu_flag():
    return menu_open if not STATIC else menu_open.value


def _slide_index():
    return gallery_index if not STATIC else gallery_index.value


def _lightbox_flag():
    return lightbox_open if not STATIC else lightbox_open.value


def _jump(href: str):
    """Scroll to an on-page target, then close the mobile menu.

    The menu state update re-renders the link, which can cancel the browser's
    own hash navigation. Scrolling in the click handler runs first.
    """
    target = href[1:] if href.startswith("#") else ""
    events = []
    if target:
        events.append(
            rx.call_script(
                "(() => {"
                f"const id = {target!r};"
                "if (id === 'top') { window.scrollTo({top: 0, behavior: 'smooth'}); return; }"
                "const el = document.getElementById(id);"
                "if (el) el.scrollIntoView({behavior: 'smooth', block: 'start'});"
                "})()"
            )
        )
    events.append(close_menu if not STATIC else close_menu())
    return events


def _chevron(points_left: bool) -> rx.Component:
    path = "M14.5 5.5 L8 12 L14.5 18.5" if points_left else "M9.5 5.5 L16 12 L9.5 18.5"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="1.6",
            stroke_linecap="round",
            stroke_linejoin="round",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _btn(label: str, href: str, kind: str = "primary") -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name=f"btn btn-{kind}",
        on_click=_jump(href),
    )


def _logo() -> rx.Component:
    return rx.el.a(
        rx.el.span(BUSINESS["mark"], class_name="logo-mark", aria_hidden="true"),
        rx.el.span(
            rx.el.span(BUSINESS["short"], class_name="logo-name"),
            rx.el.span(BUSINESS["trade"], class_name="logo-trade"),
            class_name="logo-words",
        ),
        href="#top",
        class_name="logo",
        on_click=_jump("#top"),
    )


def _rail_link(number: str, label: str, href: str) -> rx.Component:
    return rx.el.a(
        rx.el.span(number, class_name="rail-num", aria_hidden="true"),
        rx.el.span(label),
        href=href,
        class_name="rail-link",
        on_click=_jump(href),
    )


def _footer_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="footer-link",
        on_click=_jump(href),
    )


def mobile_bar() -> rx.Component:
    return rx.el.header(
        _logo(),
        rx.el.button(
            rx.el.span(class_name="burger-line"),
            rx.el.span(class_name="burger-line"),
            rx.el.span(class_name="burger-line"),
            type="button",
            class_name=rx.cond(_menu_flag(), "nav-toggle is-open", "nav-toggle"),
            aria_label=rx.cond(_menu_flag(), "Close menu", "Open menu"),
            aria_expanded=_menu_flag(),
            aria_controls="site-nav",
            on_click=toggle_menu if not STATIC else toggle_menu(),
        ),
        class_name="mobile-bar",
    )


def rail() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            f"{BUSINESS['short']}  ·  {BUSINESS['region']}",
            class_name="rail-spine",
            aria_hidden="true",
        ),
        rx.el.div(
            rx.el.div(_logo(), class_name="rail-brand"),
            rx.el.nav(
                _rail_link("01", "Why us", "#about"),
                _rail_link("02", "Services", "#services"),
                _rail_link("03", "Previous work", "#gallery"),
                _rail_link("04", "Work", "#work"),
                _rail_link("05", "Reviews", "#reviews"),
                _rail_link("06", "Area", "#area"),
                id="site-nav",
                class_name="rail-nav",
                aria_label="Page sections",
            ),
            rx.el.div(
                _btn("Request a quote", "#quote", "primary rail-quote"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="rail-phone",
                ),
                rx.el.p(BUSINESS["hours"], class_name="rail-hours"),
                class_name="rail-foot",
            ),
            class_name="rail-main",
        ),
        class_name=rx.cond(_menu_flag(), "rail is-open", "rail"),
        aria_label="Primary",
    )


def _section_heading(number: str, kicker: str, title: str, lede: str | None = None) -> rx.Component:
    children: list[rx.Component] = [
        rx.el.p(
            rx.el.span(number, class_name="section-num"),
            kicker,
            class_name="kicker",
        ),
        rx.el.h2(title, class_name="section-title"),
    ]
    if lede:
        children.append(rx.el.p(lede, class_name="lede"))
    return rx.el.div(*children, class_name="section-head")


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.p(
            rx.el.span(HERO["eyebrow"]),
            rx.el.span(BUSINESS["region"], class_name="folio-region"),
            class_name="folio",
        ),
        rx.el.div(
            rx.el.h1(
                rx.el.span(HERO["title_lead"], class_name="h1-line"),
                rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
            ),
            rx.el.div(
                rx.el.p(HERO["sub"], class_name="hero-dek"),
                rx.el.div(
                    _btn("Request a quote", "#quote", "primary"),
                    _btn(
                        f"Call {BUSINESS['phone_display']}",
                        f"tel:{BUSINESS['phone_tel']}",
                        "ghost",
                    ),
                    class_name="hero-actions",
                ),
                class_name="hero-bottom",
            ),
            class_name="hero-copy",
        ),
        rx.el.ul(
            *[
                rx.el.li(
                    rx.el.span(number, class_name="fact-num"),
                    rx.el.span(title, class_name="fact-title"),
                    rx.el.span(body, class_name="fact-body"),
                )
                for number, title, body in FACTS
            ],
            class_name="stats",
        ),
        id="top",
        class_name="hero",
        aria_label="Introduction",
    )


def about() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _section_heading("01", "Why us", "Why crews hire a lead like this"),
            rx.el.div(
                *[
                    rx.el.article(
                        rx.el.span(f"{index:02d}", class_name="reason-num", aria_hidden="true"),
                        rx.el.div(
                            rx.el.h3(item["title"]),
                            rx.el.p(item["body"]),
                        ),
                        class_name="reason",
                    )
                    for index, item in enumerate(REASONS, start=1)
                ],
                rx.el.p(
                    "Put your Washington contractor registration and insurance carrier here.",
                    class_name="fine",
                ),
                class_name="reason-list",
            ),
            class_name="about-grid",
        ),
        id="about",
        class_name="band",
    )


def services() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "02",
            "Services",
            "What we build",
            "Most of the work is houses. Some of it is a tenant space or a shop office. If it needs a permit and a crew, ask.",
        ),
        rx.el.ol(
            *[
                rx.el.li(
                    rx.el.span(f"{index:02d}", class_name="service-num"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="service-row",
                )
                for index, item in enumerate(SERVICES, start=1)
            ],
            class_name="service-list",
        ),
        id="services",
        class_name="band",
    )


def _track() -> rx.Component:
    current = _slide_index()
    return rx.el.div(
        *[
            rx.el.img(
                src=_photo(photo),
                alt=photo["alt"],
                class_name="gal-slide",
                aria_hidden=rx.cond(current == index, False, True),
            )
            for index, photo in enumerate(GALLERY)
        ],
        class_name="gal-track",
        style={"--slide": current},
    )


def _gallery_meta() -> rx.Component:
    label = caption if not STATIC else caption()
    count = count_label if not STATIC else count_label()
    return rx.el.div(
        rx.el.p(label, class_name="gal-caption"),
        rx.el.p(count, class_name="gal-count"),
        class_name="gal-meta",
    )


def gallery() -> rx.Component:
    current = _slide_index()
    return rx.el.section(
        rx.el.div(
            _section_heading(
                "03",
                "Gallery",
                "Previous work",
                "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
            ),
            class_name="gallery-head",
        ),
        rx.el.div(
            rx.el.div(
                _track(),
                rx.el.button(
                    type="button",
                    class_name="gal-open",
                    id="gallery-stage",
                    aria_label="Open larger photo",
                    on_click=open_lightbox if not STATIC else open_lightbox(),
                ),
                class_name="gal-viewport",
            ),
            rx.el.button(
                _chevron(True),
                type="button",
                id="gallery-prev",
                class_name="gal-arrow gal-prev",
                aria_label="Previous photo",
                on_click=gallery_prev if not STATIC else gallery_prev(),
            ),
            rx.el.button(
                _chevron(False),
                type="button",
                id="gallery-next",
                class_name="gal-arrow gal-next",
                aria_label="Next photo",
                on_click=gallery_next if not STATIC else gallery_next(),
            ),
            class_name="gal-frame",
            aria_hidden=_lightbox_flag(),
        ),
        _gallery_meta(),
        rx.el.div(
            *[
                rx.el.button(
                    rx.el.img(src=_photo(photo), alt="", class_name="gal-thumb-img"),
                    type="button",
                    class_name=rx.cond(current == index, "gal-thumb is-on", "gal-thumb"),
                    aria_pressed=current == index,
                    aria_label=photo["caption"],
                    on_click=show_photo(index),
                )
                for index, photo in enumerate(GALLERY)
            ],
            class_name="gal-thumbs",
            role="group",
            aria_label="Choose a photo",
        ),
        id="gallery",
        class_name="gallery-bleed",
    )


def projects() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "04",
            "Featured work",
            "Jobs in this tone",
            "Sample projects for this preview, so you can see how a finished job would read. Swap in your own.",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.p(item["where"], class_name="project-where"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="project-row",
                )
                for item in PROJECTS
            ],
            class_name="project-list",
        ),
        id="work",
        class_name="band",
    )


def reviews() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "05",
            "Reviews",
            "How the work gets described",
            "Sample comments for this preview. They are not quotes from real customers.",
        ),
        rx.el.div(
            *[
                rx.el.figure(
                    rx.el.blockquote(rx.el.p(item["quote"])),
                    rx.el.figcaption(
                        rx.el.span(item["name"], class_name="review-name"),
                        rx.el.span(item["where"], class_name="review-where"),
                    ),
                    class_name="review",
                )
                for item in REVIEWS
            ],
            class_name="review-list",
        ),
        id="reviews",
        class_name="band",
    )


def area() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "06",
            "Service area",
            "Seattle and close-in",
            "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods a short drive away. Farther out, ask.",
        ),
        rx.el.ul(
            *[rx.el.li(name) for name in NEIGHBORHOODS],
            class_name="directory",
        ),
        id="area",
        class_name="band band-last",
    )


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value=""),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def _quote_form() -> rx.Component:
    error = quote_error if not STATIC else quote_error.value
    return rx.el.form(
        rx.cond(
            error != "",
            rx.el.p(error, class_name="form-error", role="alert"),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field(
                "Email",
                "email",
                type="email",
                auto_complete="email",
                max_length=120,
            ),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="5",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note"),
        rx.el.button(
            "Request a quote",
            class_name="btn btn-primary btn-block",
            **(
                {"type": "submit"}
                if not STATIC
                else {"type": "button", "on_click": submit_quote()}
            ),
        ),
        id="quote-form",
        class_name="quote-form",
        no_validate=True,
        **({} if STATIC else {"on_submit": submit_quote}),
    )


def _confirmation() -> rx.Component:
    thanks = quote_thanks if not STATIC else quote_thanks.value
    return rx.el.div(
        rx.el.p("Request received", class_name="kicker"),
        rx.el.p(thanks, class_name="confirm-copy", role="status"),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="btn btn-ghost",
            on_click=reset_quote if not STATIC else reset_quote(),
        ),
        class_name="confirm",
    )


def quote() -> rx.Component:
    submitted = quote_submitted if not STATIC else quote_submitted.value
    return rx.el.section(
        rx.el.div(
            _section_heading(
                "07",
                "Request a quote",
                "Tell us the job",
                "Share the neighborhood, the rough budget, and what you want done. A real site would put this in front of the estimator. This one stops on the page.",
            ),
            rx.cond(submitted, _confirmation(), _quote_form()),
            class_name="quote-form-col",
        ),
        rx.el.aside(
            rx.el.p("Contact", class_name="contact-kicker"),
            rx.el.a(
                BUSINESS["phone_display"],
                href=f"tel:{BUSINESS['phone_tel']}",
                class_name="contact-phone",
            ),
            rx.el.a(
                BUSINESS["email"],
                href=f"mailto:{BUSINESS['email']}",
                class_name="contact-email",
            ),
            rx.el.p(
                BUSINESS["street"],
                rx.el.br(),
                BUSINESS["city_line"],
                class_name="contact-address",
            ),
            rx.el.p(BUSINESS["hours"], class_name="contact-hours"),
            rx.el.p(
                "Call if the job is already moving. The form is for everything else.",
                class_name="contact-note",
            ),
            class_name="contact-panel",
            aria_label="Contact",
        ),
        id="quote",
        class_name="quote-bleed",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.p(BUSINESS["short"], class_name="footer-word"),
        rx.el.p(BUSINESS["trade"], class_name="footer-trade"),
        rx.el.div(
            rx.el.div(
                rx.el.p(BUSINESS["name"], class_name="footer-name"),
                rx.el.p(
                    "General contracting for Seattle houses and small commercial jobs.",
                    class_name="fine",
                ),
            ),
            rx.el.div(
                rx.el.p("Contact", class_name="footer-label"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="footer-link footer-plain",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="footer-link footer-plain",
                ),
                rx.el.p(
                    f"{BUSINESS['street']}, {BUSINESS['city_line']}",
                    class_name="fine",
                ),
                rx.el.p(BUSINESS["hours"], class_name="fine"),
            ),
            rx.el.nav(
                rx.el.p("On this page", class_name="footer-label"),
                _footer_link("Why us", "#about"),
                _footer_link("Services", "#services"),
                _footer_link("Previous work", "#gallery"),
                _footer_link("Work", "#work"),
                _footer_link("Reviews", "#reviews"),
                _footer_link("Service area", "#area"),
                _footer_link("Request a quote", "#quote"),
                aria_label="Footer",
            ),
            class_name="footer-grid",
        ),
        rx.el.p(FOOTER_NOTE, class_name="footer-note"),
        class_name="site-footer",
    )


def _lightbox() -> rx.Component:
    return rx.cond(
        _lightbox_flag(),
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                on_click=close_lightbox if not STATIC else close_lightbox(),
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=gallery_prev if not STATIC else gallery_prev(),
                ),
                rx.el.figure(
                    rx.el.div(
                        _track(),
                        class_name="lb-viewport",
                        id="lightbox-stage",
                        on_click=close_lightbox if not STATIC else close_lightbox(),
                    ),
                    rx.el.figcaption(
                        rx.el.span(caption if not STATIC else caption()),
                        rx.el.span(
                            count_label if not STATIC else count_label(),
                            class_name="gal-count",
                        ),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=gallery_next if not STATIC else gallery_next(),
                ),
                rx.el.button(
                    "×",
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=close_lightbox if not STATIC else close_lightbox(),
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )


def index() -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            *CLIENT_VARS,
            bind_keys(),
            mobile_bar(),
            rail(),
            rx.el.div(
                rx.el.main(
                    hero(),
                    about(),
                    services(),
                    gallery(),
                    projects(),
                    reviews(),
                    area(),
                    quote(),
                    id="main",
                ),
                footer(),
                class_name="page",
            ),
            _lightbox(),
            class_name="frame",
        ),
        class_name="shell",
    )
