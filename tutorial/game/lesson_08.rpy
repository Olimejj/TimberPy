# Lesson 8: Lights, Camera, Action.
# Goal: the student uses transitions (with), a screen shake, and a small
# ATL transform of their own.

# The same transforms the lesson teaches (see examples/l8_full.txt).
transform hop:
    yoffset 0
    easein 0.12 yoffset -60
    easeout 0.12 yoffset 0

transform slide_in:
    xalign -0.5 yalign 1.0
    linear 0.6 xalign 0.5

label lesson_8:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 8: lights, camera, action!"
    t happy "Right now, pictures just pop in and out. Let's make them {i}move{/i}. Watch this."

    scene bg classroom
    with fade

    show jordan happy at slide_in

    demo_j7 "Guess what? I got an A on the quiz!"

    show jordan happy at hop

    demo_j7 "An A!"

    show jordan surprised
    with vpunch

    demo_j7 "Wait. That says A-minus."

    scene bg forest
    with dissolve

    show twolf happy at twolf_spot with dissolve

    t excited "Fade, slide, hop, shake, dissolve. Let's break it down."

label lesson_8_explain:
    show screen code_card(example("l8_with"), _("Transitions"))

    t "A {b}transition{/b} is how the screen changes from one picture to the next."
    t "Put {b}with{/b} and a transition's name on the line after a scene, show, or hide."
    t happy "{b}fade{/b} goes through black. {b}dissolve{/b} blends smoothly."
    t "{b}vpunch{/b} and {b}hpunch{/b} shake the screen, up and down or side to side. Great for surprises."
    t thinking "Others to try: {b}pixellate{/b}, {b}move{/b}, and {b}wipeleft{/b}."

    show screen code_card(example("l8_transform"), _("Your own movement"))

    t happy "For your own moves, write a {b}transform{/b}. It's in Ren'Py's animation language, called {i}ATL{/i}."
    t "This one is called {b}hop{/b}. Read it top to bottom, like a recipe:"
    t "Start with {b}yoffset 0{/b}, which is no shift up or down."
    t "Then {b}easein 0.12 yoffset -60{/b}: over 0.12 seconds, move up 60 pixels, slowing down at the end."
    t "Then {b}easeout{/b} back down to 0. Hop!"
    t thinking "Use it with {b}at{/b}, just like {b}at left{/b}: {b}show jordan happy at hop{/b}."
    t happy "{b}linear{/b} moves at a steady speed. {b}xalign{/b} is the left-to-right position: 0.0 is the left edge, 1.0 is the right."

    show screen code_card(example("l8_full"), _("A whole script.rpy"))

    t "Here's my whole demo. {b}slide_in{/b} starts Jordan off the left edge, at -0.5, and slides to the middle, at 0.5."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Open your game's script.rpy."),
        _("Add a transition to at least two scenes, like with fade or with dissolve."),
        _("Add a screen shake (with vpunch or with hpunch) to a dramatic moment."),
        _("Write your own transform, like hop, and use it with at on a character."),
        _("Save, then Play My Game. Too fast or too slow? Change the numbers and press Shift+R."),
        ], tip=_("Bonus: add repeat as the last line of a transform to make it loop forever. Dancing raccoon, anyone?"))

    if not _return:
        jump lesson_8_explain

    t excited "Things are moving! Your game has some serious style now."
    t happy "Next up: sound. Music, dings, buzzes, and whooshes."

    $ lesson_done("lesson_8")
    return
