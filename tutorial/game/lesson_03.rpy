# Lesson 3: Make a Choice.
# Goal: the student adds a menu with two choices that lead to two different
# endings, using labels and jump.

label lesson_3:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 3: choices. This is where a story turns into a {i}game{/i}."
    t excited "Let's try one. Quick, no pressure:"

    menu:
        t "What's the best school lunch?"

        "Pizza":
            t happy "Respect. Even when it's square."

        "Chicken nuggets":
            t happy "Solid. Dependable. Like a good friend."

        "Whatever's been in my backpack since last week":
            t oops "...Please throw that away."

    t thinking "You just picked from a {b}menu{/b}. Now let's build one."

label lesson_3_explain:
    show screen code_card(example("l3_full"), _("A whole script.rpy"))

    t happy "Here's a story with two endings. Look at the {b}menu:{/b} part first."
    t "Each choice is in quotes, and ends with a colon."
    t "The lines under a choice are indented again. They're what happens when you pick it."
    t thinking "Here, each choice says {b}jump{/b} and a name. That sends the game to the {b}label{/b} with that name."
    t "So picking the first choice jumps to {b}label essay:{/b}, and the game keeps going from there."
    t "Label names are one word. Use underscores instead of spaces, like {b}one_more_video{/b}."
    t happy "And each ending finishes with {b}return{/b}, which ends the game."
    t oops "Forget it, and the game keeps reading into the next label. Surprise second ending!"

    show screen code_card(example("l3_inline"), _("Choices without jumping"))

    t happy "For small reactions, you don't need labels at all. Put the lines right under the choice."
    t "After the choice, the game carries on with whatever comes after the menu."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Open your game's script.rpy."),
        _("Add a menu: to your story with at least 2 choices. Each choice ends with a colon."),
        _("Make each choice jump to its own label, and give each label a different ending that finishes with return."),
        _("Save, then play your game twice, and pick a different choice each time."),
        ], tip=_("Stuck on an error? Check your colons and your indenting first. Those are the usual suspects."))

    if not _return:
        jump lesson_3_explain

    t excited "Two endings! Your players have free will now. Hope you're ready."
    t thinking "Bonus challenge, if you finish early:"

    show screen code_card(example("l3_challenge"), _("Bonus: a choice that loops"))

    t happy "A jump can go {i}backwards{/i} too. This one keeps hitting snooze until you get up."
    t "Add a choice to your game that sends the player back to an earlier label."

    hide screen code_card
    t excited "Next up: Python! Your game is about to start remembering things."

    $ lesson_done("lesson_3")
    return
