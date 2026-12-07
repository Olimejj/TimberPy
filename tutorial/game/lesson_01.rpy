# Lesson 1: Say Something.
# Goal: the student replaces the starter lines with the opening of their own
# story, including a narrator line, and runs it.

label lesson_1:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 1: making your game talk."

label lesson_1_explain:
    t "Story games are mostly lines of dialogue. In your game's script, one line looks like this:"

    show screen code_card(example("l1_line"), _("One line of dialogue"))

    t "The {b}t{/b} at the front says who's talking. That's me."
    t "The words inside the quotes are what I say."
    t thinking "Leave the name off, and the {i}narrator{/i} says it instead. Like this:"

    show screen code_card(example("l1_narrator"), _("A narrator line"))

    "It was a normal Tuesday. Then the vending machine ate my dollar."

    t happy "See? No name on that one. That's the narrator talking."
    t "Your lines go under {b}label start:{/b}. That's where every game begins."

    show screen code_card(example("l1_full"), _("A whole script.rpy"))

    t "Keep the {b}define{/b} line at the top. It's what tells the game that {b}t{/b} means me."
    t "Delete it, and the game has no idea who {b}t{/b} is. Rude. We'll make our own characters in Lesson 2."

    t "See how the lines under {b}label start:{/b} are pushed in with 4 spaces? That's called {i}indenting{/i}."
    t oops "The game is {i}very{/i} picky about it. Forget the spaces and it gets upset."
    t happy "Don't worry, in Lesson 6 we break things on purpose and fix them."
    t "Two more rules. Your words go inside \"double quotes\"..."
    t "...and apostrophes are fine inside them. It's fine. Totally fine."
    t "And {b}return{/b} at the end means \"the game is over.\""

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("In [TIMBERPY_NAME], click your game under MY GAMES."),
        _("Under Edit File, click script.rpy. It opens in your code editor. (If it asks you to pick an editor, ask your teacher which one.)"),
        _("Change my lines into the start of {i}your{/i} story. Write at least 3 lines, and make one of them a narrator line."),
        _("Save the file: Ctrl+S (or Cmd+S on a Mac)."),
        _("Click Play My Game, then click Start in your game, and watch your lines show up."),
        ], tip=_("Pro tip: if your game is already running, press Shift+R in the game window to reload your changes."))

    if not _return:
        jump lesson_1_explain

    t excited "Look at you, writing a whole story!"
    t thinking "Bonus challenge, if you finish early:"

    show screen code_card(example("l1_challenge"), _("Bonus: bold and italics"))

    t happy "Put {{b} and {{/b} around words to make them {b}bold{/b}, and {{i} and {{/i} for {i}italics{/i}."
    t excited "Try writing a line where someone is {b}extremely dramatic{/b} about cafeteria pizza."

    hide screen code_card
    t happy "Next lesson: making your own characters, so it's not just me and the narrator."
    t thinking "Which is a shame. We're a great team."

    $ lesson_done("lesson_1")
    return
