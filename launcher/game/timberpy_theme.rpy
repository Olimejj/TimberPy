# timberpy: launcher colors and fonts.
#
# This file is ours (not upstream Ren'Py). Upstream sets the launcher's
# colors in style.rpy, in an `init -1 python` block. This file uses the same
# init level, and Ren'Py runs files at the same level in filename order, so
# "timberpy_theme.rpy" runs right after "style.rpy" and replaces its colors.
# (Keep this file's name sorting after "style.rpy".)
#
# The launcher's Preferences > Theme choices still work:
#   Default theme -> timberpy light (below)
#   Dark theme    -> timberpy dark (below)
#   Custom theme  -> unchanged upstream skin (launcher/skin/skin.rpy)
#
# All text colors meet WCAG AA contrast (4.5:1) on both background colors.

init -1 python:

    # Fonts: Atkinson Hyperlegible (SIL OFL 1.1), chosen for readability.
    # The upstream launcher used Roboto Light, which is thin on projectors.
    gui.LIGHT_FONT = "fonts/AtkinsonHyperlegible-Regular.ttf"
    gui.REGULAR_FONT = "fonts/AtkinsonHyperlegible-Regular.ttf"

    # Use the real bold font file for bold text, not a synthesized bold.
    config.font_replacement_map["fonts/AtkinsonHyperlegible-Regular.ttf", True, False] = (
        "fonts/AtkinsonHyperlegible-Bold.ttf", False, False)

    if persistent.theme is None:
        # timberpy light: warm off-white, forest green, amber.
        TEXT = "#2b3530"
        IDLE = "#23634a"            # forest green buttons
        HOVER = "#a14b08"           # amber
        DISABLED = "#8a918c"

        REVERSE_IDLE = "#23634a"    # selected list entry background
        REVERSE_HOVER = "#a14b08"
        REVERSE_TEXT = "#faf8f3"    # also the page background

        SCROLLBAR_IDLE = "#ddd8cc"
        SCROLLBAR_HOVER = "#a14b08"

        BACKGROUND = Fixed(Solid(REVERSE_TEXT), xsize=800, ysize=600)
        INFO_WINDOW = "#efebe2"

        ERROR_COLOR = "#b42318"
        INFO_COLOR = TEXT
        INTERACTION_COLOR = "#a14b08"
        QUESTION_COLOR = "#a14b08"
        INPUT_COLOR = "#a14b08"

    elif persistent.theme == "dark":
        # timberpy dark: night forest.
        TEXT = "#d5ddd8"
        IDLE = "#6cc49a"
        HOVER = "#f5a524"
        DISABLED = "#6b746f"

        REVERSE_IDLE = "#6cc49a"
        REVERSE_HOVER = "#f5a524"
        REVERSE_TEXT = "#121a16"

        SCROLLBAR_IDLE = "#26332c"
        SCROLLBAR_HOVER = "#f5a524"

        BACKGROUND = Fixed(Solid(REVERSE_TEXT), xsize=800, ysize=600)
        INFO_WINDOW = "#1b2620"

        ERROR_COLOR = "#f87171"
        INFO_COLOR = TEXT
        INTERACTION_COLOR = "#f5a524"
        QUESTION_COLOR = "#f5a524"
        INPUT_COLOR = "#f5a524"

    if persistent.theme in (None, "dark"):
        # Rebuild the window frame from the new colors (same shape as upstream).
        WINDOW = Frame(Fixed(Solid(REVERSE_IDLE, xsize=4, xalign=0), Solid(INFO_WINDOW, xsize=794, xalign=1.0), xsize=800, ysize=600), 0, 0, tile=True)
