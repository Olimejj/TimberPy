# timberpy: product name and branding, in one place.
#
# To rename the product, change TIMBERPY_NAME here. Everything in the
# launcher that shows the name reads it from this constant.
#
# This file is ours (not upstream Ren'Py). It runs at init -10, before the
# launcher's own options.rpy (init -1), so the constant is ready there.

init -10 python:
    TIMBERPY_NAME = "TimberPy"

    # Hide the launcher's "Ren'Py Website" footer link and sponsor message
    # (and the sponsor checkbox in settings). Ren'Py is credited on About.
    TIMBERPY_HIDE_RENPY_LINKS = True

    # Show "Support the original project" (Ren'Py's sponsor page) on About.
    # Ren'Py's own no_launcher_links.txt opt-out still hides it.
    TIMBERPY_SHOW_SUPPORT_LINK = True
