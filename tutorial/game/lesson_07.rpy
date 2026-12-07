# Lesson 7: Set the Scene.
# Goal: the student copies the starter pack (or their own pictures) into
# their game's images folder and uses scene, show, hide, and positions.

# Lesson 7-8 demo characters, linked to their pictures with image=, so a
# line like  demo_s7 annoyed "..."  also changes Sam's picture.
define demo_j7 = Character("Jordan", color="#7fc8f8", image="jordan")
define demo_s7 = Character("Sam", color="#c9a7ff", image="sam")

label lesson_7:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 7: pictures!"
    t happy "So far your game has been words on a black screen. Very artsy. Let's add some art."
    t excited "Meet my friends, Jordan and Sam."

    scene bg hallway with dissolve
    show jordan happy at left with dissolve
    show sam happy at right with dissolve

    demo_j7 "Did you study for the quiz?"
    demo_s7 annoyed "There's a QUIZ?"
    demo_j7 surprised "...There's a quiz."

    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t happy "Placeholder art for now, but it works the same way as real art. Here's how."

label lesson_7_explain:
    t "Pictures go in your game's {b}images{/b} folder. In [TIMBERPY_NAME], click your game, then {b}images{/b} under Open Folder."
    t "You can use .png, .jpg, or .webp pictures. I've also made you a starter pack with backgrounds, Jordan, and Sam."
    t "Its pictures are .svg files. Those work too."
    t thinking "The file name becomes the picture's name in your script. So {b}jordan happy.svg{/b} is called {b}jordan happy{/b}."
    t "Use lowercase, with a space between the parts. The first word, like {b}jordan{/b}, is who or what it is."
    t "The rest, like {b}happy{/b}, is which version. Backgrounds usually start with {b}bg{/b}."

    show screen code_card(example("l7_scene_show"), _("scene, show, and hide"))

    t happy "{b}scene{/b} clears the screen and shows a background."
    t "{b}show{/b} puts a picture on top. Showing {b}jordan surprised{/b} swaps out {b}jordan happy{/b}, because they're both Jordan."
    t "And {b}hide{/b} takes a picture away."

    show screen code_card(example("l7_positions"), _("Positions"))

    t "Add {b}at left{/b}, {b}at right{/b}, or {b}at center{/b} to say where a picture goes. Center is the default."

    show screen code_card(example("l7_full"), _("A whole script.rpy"))

    t thinking "One more trick, in the define lines: {b}image=\"jordan\"{/b}."
    t happy "That links Jordan the character to Jordan's pictures. Then {b}j surprised \"...\"{/b} changes the picture {i}and{/i} says the line."
    t "That's how Sam got annoyed back there. Very efficient. Sam would approve. Probably."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Click Open the starter pack (below). Copy the pictures from its images folder."),
        _("In [TIMBERPY_NAME], click your game, then images under Open Folder. Paste the pictures there."),
        _("In your script, start a scene with scene and a background, like scene bg classroom."),
        _("show a character, change their expression, and hide them. Try at left and at right."),
        _("Save, then Play My Game. Click Check for Mistakes if a picture doesn't show up."),
        ], tip=_("Using your own art? Name the files like the starter pack: lowercase, with spaces, like \"bg my room.png\"."),
        extra_button=STARTER_PACK_BUTTON)

    if not _return:
        jump lesson_7_explain

    t excited "Your game has pictures! It's basically a movie now. A very short, interactive movie."
    t happy "Next up: making things move. Fades, slides, and a little screen shake."

    $ lesson_done("lesson_7")
    return
