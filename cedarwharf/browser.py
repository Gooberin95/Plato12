"""Browser state for the GitHub Pages build.

Pages cannot run the Reflex backend, so the menu, gallery, and quote form
update in ``useState``. ``reflex run`` does not import this module.
"""

import json

import reflex as rx
from reflex.experimental.client_state import ClientStateVar
from reflex_base.event import EventChain
from reflex_base.vars import VarData
from reflex_base.vars.base import Var
from reflex_base.vars.function import FunctionVar

from cedarwharf.copy import BUDGETS, GALLERY, PROJECT_TYPES, THANKS, TIMELINES

menu_open = ClientStateVar.create("menuOpen", False)
gallery_index = ClientStateVar.create("galleryIndex", 0)
lightbox_open = ClientStateVar.create("lightboxOpen", False)
quote_submitted = ClientStateVar.create("quoteSubmitted", False)
quote_error = ClientStateVar.create("quoteError", "")
quote_thanks = ClientStateVar.create("quoteThanks", "")

CLIENT_VARS = (
    menu_open,
    gallery_index,
    lightbox_open,
    quote_submitted,
    quote_error,
    quote_thanks,
)

_CAPTIONS = json.dumps([photo["caption"] for photo in GALLERY])
_COUNT = len(GALLERY)
_TYPES = json.dumps(PROJECT_TYPES)
_BUDGETS = json.dumps(BUDGETS)
_TIMELINES = json.dumps(TIMELINES)
_THANKS = json.dumps(THANKS)


def _get(var: ClientStateVar) -> str:
    return f"refs['_client_state_{var._getter_name}']"


def _set(var: ClientStateVar) -> str:
    return f"refs['_client_state_{var._setter_name}']"


def _data(*deps: ClientStateVar) -> VarData | None:
    return VarData.merge(*(dep._var_data for dep in deps))


def client_expr(expression: str, *deps: ClientStateVar) -> Var:
    return Var(_js_expr=expression, _var_data=_data(*deps))


def client_action(body: str, *deps: ClientStateVar) -> EventChain:
    return client_expr(f"() => {{ {body} }}", *deps).to(FunctionVar, EventChain)


def toggle_menu():
    return client_action(
        f"{_set(menu_open)}(!{_get(menu_open)});",
        menu_open,
    )


def close_menu():
    return menu_open.set_value(False)


def gallery_prev():
    return client_action(
        f"const n = {_COUNT}; const i = Number({_get(gallery_index)}) || 0;"
        f"{_set(gallery_index)}((i - 1 + n) % n);",
        gallery_index,
    )


def gallery_next():
    return client_action(
        f"const n = {_COUNT}; const i = Number({_get(gallery_index)}) || 0;"
        f"{_set(gallery_index)}((i + 1) % n);",
        gallery_index,
    )


def show_photo(index: int):
    return gallery_index.set_value(index)


def open_lightbox():
    return lightbox_open.set_value(True)


def close_lightbox():
    return lightbox_open.set_value(False)


def caption():
    return client_expr(
        f"({_CAPTIONS}[Number({_get(gallery_index)}) || 0] || '')",
        gallery_index,
    )


def count_label():
    return client_expr(
        f"((Number({_get(gallery_index)}) || 0) + 1) + ' / ' + {_COUNT}",
        gallery_index,
    )


def submit_quote():
    body = f"""
        const form = document.getElementById('quote-form');
        const data = form ? Object.fromEntries(new FormData(form).entries()) : {{}};
        const name = String(data.name || '').trim();
        const phone = String(data.phone || '').trim();
        const email = String(data.email || '').trim();
        const projectType = String(data.project_type || '').trim();
        const neighborhood = String(data.neighborhood || '').trim();
        const budget = String(data.budget || '').trim();
        const timeline = String(data.timeline || '').trim();
        const description = String(data.description || '').trim();
        const problems = [];
        if (name.length < 2) problems.push('your name');
        if ((phone.match(/\\d/g) || []).length < 7) problems.push('a phone number');
        if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)) problems.push('a valid email');
        if (!{_TYPES}.includes(projectType)) problems.push('a project type');
        if (neighborhood.length < 2) problems.push('the address or neighborhood');
        if (!{_BUDGETS}.includes(budget)) problems.push('a budget range');
        if (!{_TIMELINES}.includes(timeline)) problems.push('a timeline');
        if (description.length < 8) problems.push('a short description of the work');
        if (problems.length) {{
            let message = problems[0];
            if (problems.length === 2) message = problems[0] + ' and ' + problems[1];
            else if (problems.length > 2) {{
                message = problems.slice(0, -1).join(', ') + ', and ' + problems[problems.length - 1];
            }}
            {_set(quote_error)}('Add ' + message + '.');
            {_set(quote_thanks)}('');
            {_set(quote_submitted)}(false);
            return;
        }}
        const first = name.split(/\\s+/)[0].slice(0, 40);
        {_set(quote_error)}('');
        {_set(quote_thanks)}({_THANKS}.replace('{{name}}', first));
        {_set(quote_submitted)}(true);
    """
    return client_action(
        body,
        quote_error,
        quote_thanks,
        quote_submitted,
    )


def reset_quote():
    return client_action(
        f"{_set(quote_submitted)}(false); {_set(quote_error)}(''); {_set(quote_thanks)}('');",
        quote_submitted,
        quote_error,
        quote_thanks,
    )
