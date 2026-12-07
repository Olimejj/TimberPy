# Lesson 0: Meet T-Wolf.
# Goal: the student makes a new game in the launcher and runs it.

label lesson_0:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Hey! I'm [TWOLF_NAME]."
    t excited "School mascot. Part-time game developer. Full-time wolf."
    t happy "I'm going to show you how to make your own games with [TIMBERPY_NAME]."
    t thinking "Here's how it works. Every lesson, I show you one new thing..."
    t happy "...then you go build it in {i}your own{/i} game and play it."
    t "No hour-long lectures. No pop quizzes. Just making stuff."

label lesson_0_explain:
    t excited "First up: making your game. It takes about a minute."
    t happy "Keep this tutorial open. You'll switch between it and the [TIMBERPY_NAME] window, the one with MY GAMES at the top."
    t "There, click {b}+ New Game{/b}."
    t thinking "The first time, it asks where to keep your games. Pick a folder you'll find again, like Documents."
    t happy "Then give your game a name. \"My First Game\" works. So does \"Untitled Masterpiece\"."
    t thinking "It'll ask a few questions about size and colors. Pick whatever you like. You can change all of it later."
    t happy "Then click {b}Play My Game{/b}. When your game's title screen shows up, click {b}Start{/b}."

    window hide
    call screen your_turn([
        _("Switch to the [TIMBERPY_NAME] window (the one that says MY GAMES)."),
        _("Click + New Game. If it asks where to keep your games, pick a folder you'll find again, like Documents."),
        _("Click Continue, then type a name for your game."),
        _("Pick any size and colors. Click Continue until your game shows up under MY GAMES."),
        _("Make sure your game is selected, then click Play My Game."),
        _("Your game's title screen opens. Click Start."),
        ], tip=_("You should see me say \"Hey, it works!\" in your game. Then come back here."))

    if not _return:
        jump lesson_0_explain

    t excited "You did it! You're officially a game developer."
    t happy "Put it on your resume. Actually... maybe wait a few lessons."
    t "Right now your game is just me saying hi. Next lesson, it starts saying {i}your{/i} stuff."

    $ lesson_done("lesson_0")
    return
