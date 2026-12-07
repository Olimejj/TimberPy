# Lesson 4: Python in Your Story.
# Goal: the student adds a variable with default, changes it with $ inside
# choices, shows it with [ ], and uses if to pick an ending. Also asks for
# the player's name with renpy.input.

# Variables for the live demo (demo_ prefix keeps them apart from the
# tutorial's own).
default demo_name = ""
default demo_money = 5

label lesson_4:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t excited "Lesson 4: Python!"
    t happy "Good news, Python fans. [TIMBERPY_NAME] games {i}are{/i} Python, under the hood."
    t "Your script has two kinds of lines: story lines, like the ones you've been writing, and Python."
    t thinking "First, a demo. What's your name?"

    $ demo_name = renpy.input(_("Type your name and press Enter:"), length=20).strip() or "Mystery Student"

    t excited "Nice to meet you, [demo_name]!"
    t happy "That was one line of Python, asking you a question and saving the answer in a variable."
    t "Now watch this. You have $5 for lunch."

    $ demo_money = 5

label lesson_4_demo_menu:
    menu:
        t "You have $[demo_money]. What do you buy?"

        "Pizza ($3)" if demo_money >= 3:
            $ demo_money -= 3
            t happy "Pizza acquired."
            jump lesson_4_demo_menu

        "Cookie ($1)" if demo_money >= 1:
            $ demo_money -= 1
            t happy "Cookie acquired."
            jump lesson_4_demo_menu

        "I'm done":
            pass

    if demo_money == 5:
        t thinking "You didn't buy anything. Saving up for something? Respect."
    elif demo_money > 0:
        t happy "You've got $[demo_money] left. Responsible {i}and{/i} fed."
    else:
        t oops "You spent every last dollar. Bold strategy, [demo_name]."

    t happy "The game {i}remembered{/i} your money, changed it, and chose what I said based on it. Let's see how."

label lesson_4_explain:
    show screen code_card(example("l4_vars"), _("A variable"))

    t "{b}default money = 5{/b} makes a variable called money, and sets it to 5 when the game starts."
    t thinking "Use {b}default{/b} for anything that changes while you play, like money, a score, or a name. It gets saved with the player's save files."
    t "That's the difference from {b}define{/b}, which is for things that never change, like characters."
    t happy "A line starting with {b}${/b} is one line of Python. {b}$ money -= 3{/b} takes away 3."
    t "And square brackets in dialogue show a variable's value. So {b}[[money]{/b} shows 2."

    show screen code_card(example("l4_if"), _("Choosing what happens with if"))

    t "{b}if{/b}, {b}elif{/b}, and {b}else{/b} work just like in Python: a condition, a colon, and indented lines under it."
    t thinking "Only the first one that's true runs."

    show screen code_card(example("l4_name"), _("Asking for the player's name"))

    t happy "{b}renpy.input(){/b} asks the player to type something, and gives you back the text."
    t "{b}.strip() or \"Alex\"{/b} is plain Python: if they type nothing, the name is Alex."
    t excited "And look at the define line: a character whose name is {b}[[player_name]{/b}. The player's name shows up above their lines!"

    show screen code_card(example("l4_full"), _("A whole script.rpy: the lunch budget"))

    t happy "Here it all is together. One more trick in there:"
    t "Put {b}if{/b} and a condition after a choice, and that choice only shows up when the condition is true. No money, no pizza."
    t thinking "And {b}pass{/b} means \"do nothing\", just like Python."

    t oops "One last thing. If your Python has a mistake, the game shows an error screen. That's normal! It happens to everyone."
    t happy "Find the file name and line number on it. That's where the problem is."
    t "Fix the line, save, and click {b}Reload{/b} on the error screen to try again."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Open your game's script.rpy."),
        _("Add a default line for something your story keeps track of: money, energy, a score, friends made, anything."),
        _("In your menu choices, change it with $ lines."),
        _("Show it to the player in a line of dialogue with [[ ]."),
        _("Use if, elif, and else to give a different ending depending on its value."),
        _("Save, and play until you've seen at least 2 different endings."),
        ], tip=_("Want more? Ask for the player's name with renpy.input() and use it in your dialogue."))

    if not _return:
        jump lesson_4_explain

    t excited "Your game has a memory now. That's a big deal!"
    t happy "Next lesson: full Python blocks, your own functions, and random numbers. We're building a mini-game."

    $ lesson_done("lesson_4")
    return
