# Lesson 10: Make It Yours.
# Goal: the student changes their game's title, colors, title screen
# picture, and (optionally) font and credits.

label lesson_10:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 10: make it yours!"
    t thinking "Right now your game's title screen is... fine. Default. Beige, emotionally."
    t excited "Let's give it a real name, your colors, and your own title picture."

label lesson_10_explain:
    show screen code_card(example("l10_options"), _("Your game's name"))

    t happy "Your game's settings live in {b}options.rpy{/b}. Open it from Edit File in [TIMBERPY_NAME], next to script.rpy."
    t "{b}config.name{/b} is your game's title. It shows on the title screen and the window."
    t "Keep the {b}_(\"...\"){/b} around it. That marks text the game could be translated into other languages."
    t "{b}config.version{/b} is your version number. Bump it up each time you share a new version."

    show screen code_card(example("l10_about"), _("Credits"))

    t happy "{b}gui.about{/b} is the text on your game's About screen. Put your credits there."
    t thinking "Used someone else's art, music, or fonts? Credit them here, too. It's the right thing to do."

    show screen code_card(example("l10_gui"), _("Colors"))

    t "Colors and fonts live in {b}gui.rpy{/b}. The accent color is the main color for buttons and highlights."
    t happy "Or let [TIMBERPY_NAME] do it: click {b}Change Game Look (GUI){/b}, then {b}Choose new colors, then regenerate image files{/b}."
    t thinking "Heads up: that redraws the buttons and bars. It won't touch your title screen picture, though."

    t happy "Speaking of which. Your title screen picture is the file {b}main_menu.png{/b} in your game's {b}gui{/b} folder."
    t "Make a picture the same size as your game, and save it over that file. Same name, same folder."
    t thinking "Not sure what size your game is? Look near the top of gui.rpy for a line like {b}gui.init(1280, 720){/b}. That's width and height."

    show screen code_card(example("l10_font"), _("Fonts"))

    t happy "For a new font, put the font file, ending in .ttf or .otf, in your game folder. Then point these three lines at it."
    t "Free fonts with an open license, like the ones on Google Fonts, are safe to use in a game you share."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("In options.rpy, give your game a real name with config.name, and add your credits to gui.about."),
        _("Click Change Game Look (GUI) and pick new colors. (Or change gui.accent_color in gui.rpy.)"),
        _("Make a title screen picture the same size as your game, and save it as gui/main_menu.png."),
        _("Optional: add a font and use it in gui.rpy."),
        _("Click Play My Game and admire your title screen."),
        ], tip=_("No drawing program? A screenshot or photo you took works, as long as it's the right size."))

    if not _return:
        jump lesson_10_explain

    t excited "Now {i}that's{/i} a title screen. It looks like a real game, because it is one."
    t happy "Last lesson: sharing it with the world. Or at least your friends."

    $ lesson_done("lesson_10")
    return
