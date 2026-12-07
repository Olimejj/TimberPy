# Screens and helpers for the tutorial: the lesson list, the code card that
# shows example code, and the "Your turn!" checklist.

################################################################################
# Lessons
################################################################################

# Each lesson: (label, title, what it teaches). A lesson whose label doesn't
# exist yet shows as "Coming soon".
define LESSONS = [
    ("lesson_0", _("Meet [TWOLF_NAME]"), _("How this works, and making your first game")),
    ("lesson_1", _("Say Something"), _("Dialogue and the narrator")),
    ("lesson_2", _("Who's Talking?"), _("Making your own characters")),
    ("lesson_3", _("Make a Choice"), _("Menus, labels, and jumps")),
    ("lesson_4", _("Python in Your Story"), _("Variables, $, if, and showing values with [[ ]")),
    ("lesson_5", _("Python Power Tools"), _("Python blocks, functions, and random: build a mini-game")),
    ("lesson_6", _("Oops! Fixing Mistakes"), _("Reading errors, Check for Mistakes, and the console")),
    ("lesson_7", _("Set the Scene"), _("Backgrounds and character pictures")),
    ("lesson_8", _("Lights, Camera, Action"), _("Transitions and movement")),
    ("lesson_9", _("Sound On"), _("Music and sound effects")),
    ("lesson_10", _("Make It Yours"), _("Your game's title, colors, and fonts")),
    ("lesson_11", _("Share It"), _("Packaging your game for friends")),
]

default persistent.lessons_done = set()

init python:

    def lesson_done(label):
        """Mark a lesson as finished (shows a check on the lesson list)."""
        persistent.lessons_done = set(persistent.lessons_done) | {label}

    def all_lessons_done():
        return all(lbl in persistent.lessons_done for lbl, title, what in LESSONS)

################################################################################
# Code examples
################################################################################

init python:
    import re

    CODE_KEYWORDS = {
        "define", "default", "label", "menu", "jump", "call", "return",
        "scene", "show", "hide", "with", "at", "if", "elif", "else", "play",
        "stop", "queue", "image", "transform", "python", "init", "screen",
        "pause", "voice", "and", "or", "not", "True", "False", "None",
        "while", "pass", "def", "global", "for", "in", "import", "from",
    }

    CODE_COLORS = {
        "keyword": "#f5a524",
        "string": "#9ad99c",
        "comment": "#8a9a91",
    }

    _code_token = re.compile(r'("(?:[^"\\]|\\.)*"?)|(#.*$)|([A-Za-z_]\w*)|(.)')

    def _escape(s):
        # Show text exactly as written: { and [ are special in Ren'Py text.
        return s.replace("{", "{{").replace("[", "[[")

    def code_markup(src):
        """Turn Ren'Py code into colored Ren'Py text markup."""
        out = []
        for line in src.split("\n"):
            parts = []
            for string, comment, word, other in _code_token.findall(line):
                if string:
                    parts.append("{color=%s}%s{/color}" % (CODE_COLORS["string"], _escape(string)))
                elif comment:
                    parts.append("{color=%s}%s{/color}" % (CODE_COLORS["comment"], _escape(comment)))
                elif word in CODE_KEYWORDS:
                    parts.append("{color=%s}%s{/color}" % (CODE_COLORS["keyword"], word))
                else:
                    parts.append(_escape(word or other))
            out.append("".join(parts))
        return "\n".join(out)

    def example(name):
        """Load example code from game/examples/<name>.txt."""
        with renpy.open_file("examples/" + name + ".txt", encoding="utf-8") as f:
            return f.read().rstrip("\n")

################################################################################
# Styles
################################################################################

style tut_panel is frame:
    background Frame(Solid("#121a16ee"), 0, 0)
    padding (36, 28)
    xpos 50
    ypos 40
    xsize 760

style tut_title is text:
    font "fonts/AtkinsonHyperlegible-Bold.ttf"
    size 38
    color "#f5a524"

style tut_text is text:
    size 24
    color "#e6ede9"

style tut_small is tut_text:
    size 20
    color "#aab8b0"

style tut_button is button:
    background "#23634a"
    hover_background "#a14b08"
    insensitive_background "#2a332e"
    padding (20, 10)

style tut_button_text is text:
    size 24
    color "#ffffff"
    insensitive_color "#7d8a83"

style tut_quiet_button is tut_button:
    background "#2a3a32"

style tut_quiet_button_text is tut_button_text

style code_frame is frame:
    background Frame(Fixed(Solid("#0b100d"), Solid("#f5a524", xsize=6)), 8, 8)
    padding (30, 14, 16, 14)
    xpos 50
    ypos 24
    xsize 760
    # The height is set in the code_card screen, from the space left above
    # the dialogue box, so the card never covers it. Long code scrolls inside.

style code_caption is text:
    font "fonts/AtkinsonHyperlegible-Bold.ttf"
    size 20
    color "#aab8b0"

style code_text is text:
    font "fonts/AtkinsonHyperlegibleMono.ttf"
    size 22
    color "#e6ede9"

style code_copy is tut_quiet_button:
    padding (14, 6)

style code_copy_text is tut_button_text:
    size 18

################################################################################
# Screens
################################################################################

## The lesson list. Returns the label of the chosen lesson.
##
## One line per lesson, inside a scrolling area so the list can grow without
## pushing Quit off the screen. Hovering a lesson shows what it teaches.
screen lesson_hub():

    default about = _("Pick a lesson. Start at the top if you're new!")

    add "bg forest"
    add "twolf happy" at twolf_spot

    frame:
        style "tut_panel"
        ypos 30
        ysize 660

        fixed:

            vbox:
                spacing 10

                text _("Learn with [TWOLF_NAME]") style "tut_title"
                text about style "tut_small" ysize 52

                viewport:
                    ysize 430
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    side_spacing 8

                    vbox:
                        spacing 4

                        for number, (lbl, title, what) in enumerate(LESSONS):
                            $ ready = renpy.has_label(lbl)
                            $ done = lbl in persistent.lessons_done

                            button:
                                style "tut_button"
                                xfill True
                                padding (14, 5)
                                action (Return(lbl) if ready else None)
                                sensitive ready
                                hovered SetScreenVariable("about", what if ready else _("Coming soon!"))

                                hbox:
                                    spacing 12
                                    text "[number]" style "tut_button_text" size 22 min_width 30
                                    text title style "tut_button_text" size 22 xsize 470
                                    if done:
                                        text _("Done!") style "tut_button_text" size 18 color "#f5a524" yalign 0.5
                                    elif not ready:
                                        text _("Soon") style "tut_button_text" size 18 yalign 0.5

            textbutton _("Quit") style "tut_quiet_button" action Quit(confirm=False) yalign 1.0


## Shows example code in the top-left corner, next to T-Wolf.
##
## The card has a fixed size (style code_frame) so it never covers the
## dialogue. The caption and Copy button stay at the top; the code scrolls
## (mouse wheel, drag, or the scrollbar) when it's too long to fit.
screen code_card(code, caption=None):
    zorder 10

    # Fit between the top of the screen and the dialogue box, with a gap.
    # gui.textbox_height is larger on small (phone) screens.
    $ card_height = config.screen_height - gui.textbox_height - 24 - 19
    # Minus padding (28), the caption row (40), and spacing (10).
    $ code_height = card_height - 78

    frame:
        style "code_frame"
        ysize card_height

        vbox:
            spacing 10

            fixed:
                ysize 40
                text (caption or "") style "code_caption" yalign 0.5
                textbutton _("Copy code") style "code_copy" action CopyToClipboard(code) xalign 1.0 yalign 0.5

            viewport:
                ysize code_height
                mousewheel True
                draggable True
                scrollbars "vertical"
                side_spacing 10

                text code_markup(code) style "code_text"


## The "Your turn!" checklist. Returns True when the student is done, or
## False to hear the explanation again. extra_button is an optional
## (label, action) pair, such as STARTER_PACK_BUTTON.
screen your_turn(steps, tip=None, extra_button=None):
    modal True
    zorder 20

    frame:
        style "tut_panel"

        has vbox spacing 14

        text _("Your turn!") style "tut_title"

        for i, step in enumerate(steps):
            hbox:
                spacing 14
                text "[i + 1]." style "tut_text" color "#f5a524" min_width 34
                text step style "tut_text" xmaximum 640

        if tip:
            null height 4
            text tip style "tut_small"

        null height 8

        hbox:
            spacing 16
            textbutton _("I did it!") style "tut_button" action Return(True)
            textbutton _("Explain it again") style "tut_quiet_button" action Return(False)
            if extra_button:
                textbutton extra_button[0] style "tut_quiet_button" action extra_button[1]

################################################################################
# Lint check: every example(...) used in the lessons must have a file in
# game/examples/, and the code highlighter must handle it.
################################################################################

init python:

    def _check_examples():
        import os
        used = set()
        for fn in renpy.list_files():
            if fn.endswith(".rpy"):
                with renpy.open_file(fn, encoding="utf-8") as f:
                    used.update(re.findall(r'example\("([\w-]+)"\)', f.read()))
        for name in sorted(used):
            try:
                code_markup(example(name))
            except Exception as e:
                print("Tutorial example %r is broken: %s" % (name, e))

    config.lint_hooks.append(_check_examples)
