# Lesson 5: Python Power Tools.
# Goal: the student writes a function in init python, uses renpy.random,
# and calls it from their story to make a small mini-game.

# The live demo: rock, paper, scissors against T-Wolf. Same idea as the
# l5_full example, with demo_ names so it can't clash with the tutorial.
default demo_wins = 0
default demo_losses = 0
default demo_message = ""

init python:

    DEMO_MOVES = ["rock", "paper", "scissors"]

    def demo_beats(a, b):
        return (a, b) in [("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")]

    def demo_play_round(you):
        global demo_wins, demo_losses
        wolf = renpy.random.choice(DEMO_MOVES)
        if demo_beats(you, wolf):
            demo_wins += 1
            return "I picked " + wolf + ". You win this one!"
        elif demo_beats(wolf, you):
            demo_losses += 1
            return "I picked " + wolf + ". Ha! Wolf wins!"
        else:
            return "I picked " + wolf + " too. Tie!"

label lesson_5:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t excited "Lesson 5: Python power tools. Today we build a mini-game."
    t happy "Actually, I already built one. Rock, paper, scissors. First to 2 wins. Ready?"

    $ demo_wins = 0
    $ demo_losses = 0

    while demo_wins < 2 and demo_losses < 2:
        menu:
            "Rock":
                $ demo_message = demo_play_round("rock")
            "Paper":
                $ demo_message = demo_play_round("paper")
            "Scissors":
                $ demo_message = demo_play_round("scissors")

        t "[demo_message] Score: you [demo_wins], me [demo_losses]."

    if demo_wins == 2:
        t oops "You beat me?! Okay. Okay. Best of 99."
    else:
        t excited "The wolf wins! Awoooo!"

    t happy "That whole game is about 30 lines. Let's look at how."

label lesson_5_explain:
    show screen code_card(example("l5_block"), _("A Python block"))

    t "A {b}${/b} line is one line of Python. For more lines, use a {b}python:{/b} block."
    t "Everything indented under it is plain Python: lists, loops, whatever you need."
    t thinking "Variables you set in it, like {b}found{/b}, are game variables. You can show them in dialogue with [[ ]."
    t happy "See {b}renpy.random{/b}? Use it instead of Python's {b}random{/b} module in your games."
    t "It works with rollback. If a player scrolls back and tries again, they get the same roll instead of re-rolling until they win. Sneaky players, foiled."

    show screen code_card(example("l5_function"), _("Your own function"))

    t "To write your own functions, put them in an {b}init python:{/b} block."
    t "{b}init python{/b} runs once, when the game starts, before the story begins. Perfect for {b}def{/b}."
    t happy "Then call your function from your story with a {b}${/b} line."

    show screen code_card(example("l5_global"), _("Changing a game variable in a function"))

    t thinking "One gotcha. If a function changes a game variable, say {b}global{/b} first, just like with a module variable in Python."
    t "Game variables live in one big module, called the {i}store{/i}. Your functions live there too."

    show screen code_card(example("l5_full"), _("A whole script.rpy: rock, paper, scissors"))

    t happy "And here's my whole game. Three new things in there:"
    t "{b}while{/b} repeats the lines under it, like a Python while loop. Here it keeps playing until someone has 3 wins."
    t "{b}MOVES{/b} is set in init python, because it never changes. Like {b}define{/b}, it isn't saved."
    t "And the strings in triple quotes are docstrings. Totally optional, but they make your code nicer to read."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Open your game's script.rpy."),
        _("Add an init python: block with a function of your own. Use renpy.random in it."),
        _("Call your function from your story with a $ line, and show the result with [[ ]."),
        _("Make the result matter: use if to change what happens next."),
        _("Save, and play a few times to see different random results."),
        ], tip=_("Ideas: a coin flip, a dice roll to dodge a dodgeball, a random pop quiz question, or my rock, paper, scissors with your own twist."))

    if not _return:
        jump lesson_5_explain

    t excited "You made a mini-game! With functions! In a story! I'm a proud wolf."
    t thinking "Bonus challenge, for real programmers:"
    t happy "While your game is running, press {b}Shift+O{/b} to open the console. You can type Python right there, while the game runs."
    t "Try typing the name of one of your variables to see its value. Or change it, like {b}wins = 2{/b}, then close the console and keep playing."
    t thinking "That's a great way to test the endings without playing the whole game every time."
    t happy "Next lesson: what to do when things go wrong. Because they will. That's programming."

    $ lesson_done("lesson_5")
    return
