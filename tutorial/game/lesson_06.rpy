# Lesson 6: Oops! Fixing Mistakes.
# Goal: the student breaks their game on purpose in three ways, reads each
# error, and fixes it. They also use Check for Mistakes.
#
# The error messages quoted here are the real ones from Ren'Py 8.6
# (checked by running each broken example through lint).

label lesson_6:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 6: fixing mistakes."
    t oops "Every game developer breaks their game. Constantly. I broke mine three times this morning."
    t happy "The trick isn't never making mistakes. It's knowing how to find them fast. Let's play a game: {i}spot the bug{/i}."

label lesson_6_spot:
    show screen code_card(example("l6_bug_quote"), _("Bug #1"))

    menu:
        t thinking "What's wrong with this code?"

        "A quotation mark is missing":
            t excited "Yes! The first line never closes its quotes."
        "The dog really did eat the homework":
            t oops "Probably, but that's not the bug. The first line never closes its quotes."
        "Nothing, it's fine":
            t oops "Look again. The first line never closes its quotes."

    t happy "Here's the sneaky part. The error says the problem is on line 4, the line {i}after{/i} the mistake."
    t "The game keeps reading, looking for the closing quote, and only gives up later."
    t thinking "So if the line in the error looks fine, check the line above it."

    show screen code_card(example("l6_bug_colon"), _("Bug #2"))

    menu:
        t thinking "What about this one?"

        "label start needs a colon at the end":
            t excited "Exactly. Lines that start a block, like label, menu, and if, end with a colon."
        "The quotes are wrong":
            t oops "The quotes are fine this time. It's the missing colon after label start."
        "It should say label begin":
            t oops "Nope, start is right. It's the missing colon after it."

    t happy "Ren'Py even tells you: {i}expected ':' not found.{/i} Thanks, Ren'Py."

    show screen code_card(example("l6_bug_indent"), _("Bug #3"))

    menu:
        t thinking "Last one. What's wrong here?"

        "The second line is pushed in too far":
            t excited "You got it! Lines in the same block need exactly the same indenting."
        "It needs more quotes":
            t oops "Not this time. The second line is pushed in 2 spaces too far."
        "T-Wolf should never ask why":
            t oops "Rude. Also wrong. The second line is pushed in too far."

    t happy "The error for that one even suggests a fix: {i}Please check this line's indentation.{/i}"

label lesson_6_explain:
    hide screen code_card
    t happy "Those three are all the same kind of mistake: the game can't even {i}read{/i} your script."
    t "When that happens, your game shows a screen that says {b}Parsing the script failed.{/b}"
    t "It lists every problem, with the file name and line number. Fix them, save, and click {b}Reload{/b}."

    show screen code_card(example("l6_bug_python"), _("A different kind of bug"))

    t thinking "This one's different. The game can read it just fine. It only breaks when that line {i}runs{/i}."
    t "money is a number, and \"5\" in quotes is text. Python can't add a number and text."
    t "So when the game gets there, you see {b}An exception has occurred.{/b} and a Python error, like a TypeError."
    t happy "On that screen, {b}Rollback{/b} goes back a step, and {b}Reload{/b} reloads your fixed script."
    t "{b}Ignore{/b} skips the broken line and keeps going. Handy for testing, but fix it for real afterward."

    show screen code_card(example("l6_bug_python_fixed"), _("Fixed: 5 without quotes is a number"))

    t happy "Without the quotes, 5 is a number, and it works."

    show screen code_card(example("l6_bug_character"), _("A bug you can catch early"))

    t thinking "Last tool. Some bugs only show up when a player reaches them, like this character nobody defined."
    t "So in [TIMBERPY_NAME], click {b}Check for Mistakes{/b}. It reads your whole game without playing it."
    t happy "For this one it says: {i}Could not evaluate 'j'... Perhaps you forgot to define a character?{/i}"
    t "It also finds jumps to labels that don't exist, and pictures you forgot to add. Use it before you share your game!"

    hide screen code_card
    t excited "Your turn! Time to break things. On purpose. For science."

    window hide
    call screen your_turn([
        _("Make a copy of your script first: in your editor, select all, copy, and paste it somewhere safe."),
        _("Break your game: delete a closing quotation mark. Save, click Play My Game, and read the error. Then fix it."),
        _("Break it again: delete the colon after a label or menu. Read the error, then fix it."),
        _("Break it with Python: add 1 to some text, like $ x = \"hi\" + 1. Play until it runs, read the error, then fix it."),
        _("Click Check for Mistakes in [TIMBERPY_NAME] and fix anything it finds."),
        ], tip=_("Reading errors is a superpower. Most bugs are a missing quote, colon, or space."))

    if not _return:
        jump lesson_6_explain

    t excited "You broke your game three times and fixed it three times. That's literally the job."
    t happy "Next up: pictures! Let's make your game look like a game."

    $ lesson_done("lesson_6")
    return
