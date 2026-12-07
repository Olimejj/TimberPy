# Lesson 2: Who's Talking?
# Goal: the student defines at least two characters of their own, with
# different colors, and has them talk.

label lesson_2:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 2: making your own characters."
    t thinking "So far your game has two people in it: me and the narrator. Great cast. Small cast."

label lesson_2_explain:
    t happy "To add a character, you {b}define{/b} them at the top of script.rpy, like this:"

    show screen code_card(example("l2_define"), _("Two new characters"))

    t "Each line makes one character. Let's take it apart."
    t "{b}j{/b} is the short name. That's what you type in front of their lines, so keep it short."
    t "{b}\"Jordan\"{/b} is the name the player sees, above the dialogue."
    t "And {b}color{/b} is the color of that name. \"#7fc8f8\" is a color code. This one is sky blue."
    t excited "Here they are in action:"

    show screen code_card(example("l2_full"), _("A whole script.rpy"))

    "Group project day. Four people in the group. Two of them showed up."
    demo_j "Okay, so who's doing the slides?"
    demo_s "I thought YOU were doing the slides."
    demo_j "I thought Taylor was doing the slides."
    "Taylor was not doing the slides. Taylor was at the dentist."
    t "Classic group project."

    t thinking "Psst, Python fans: {b}j{/b} is just a Python variable, and {b}Character(...){/b} is a Python function call."
    t happy "So short names follow Python's rules: letters, numbers, and underscores, no spaces, and they can't start with a number."
    t "And use a different short name for each character. Two characters both called {b}j{/b}? Chaos."
    t "{b}define{/b} is for things that never change while the game runs. Characters are perfect for that."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Open your game's script.rpy (MY GAMES, then your game, then Edit File, then script.rpy)."),
        _("Under my define line, add a define line for at least 2 characters of your own. Give each one a different color."),
        _("Write a scene where they talk to each other. Use their short names in front of their lines."),
        _("Save, then click Play My Game and Start."),
        ], tip=_("Colors: search \"color picker\" online and copy the code that starts with #. Light colors are easiest to read."))

    if not _return:
        jump lesson_2_explain

    t excited "Your game has a cast now! Look at them go."
    t thinking "Bonus challenge, if you finish early:"

    show screen code_card(example("l2_challenge"), _("Bonus: a mystery character"))

    t happy "Make a character whose name is a mystery, like \"Unknown Number\" or \"???\". Then reveal who it really was."
    t "Hint: that's two different characters. One with the mystery name, and one with the real name."

    hide screen code_card
    t excited "Next up: choices! Your players finally get to decide things."

    $ lesson_done("lesson_2")
    return
