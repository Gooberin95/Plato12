import reflex as rx

config = rx.Config(
    app_name="cedarwharf",
    show_built_with_reflex=False,
    telemetry_enabled=False,
    disable_plugins=[rx.plugins.SitemapPlugin],
)
