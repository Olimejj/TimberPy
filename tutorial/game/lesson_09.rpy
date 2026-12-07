# Lesson 9: Sound On.
# Goal: the student copies sounds into their game's audio folder and uses
# play music, play sound, and stop music.

label lesson_9:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 9: sound!"
    t thinking "Quick check: are your speakers or headphones on? This lesson is a lot less fun on mute."
    t excited "Pop quiz time. In the cafeteria. With music."

    play music lunch_break fadein 1.0

    scene bg cafeteria
    with fade

    show twolf happy at twolf_spot

    menu:
        t "What's 7 times 8?"

        "56":
            play sound ding
            t excited "Correct! Have a cookie."

        "54":
            play sound buzz
            t oops "So close. No cookie."

    play sound whoosh
    t happy "That's a whoosh. Every game needs a whoosh."

    stop music fadeout 2.0

    t "And that was the music fading out. Let's see how it works."

    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

label lesson_9_explain:
    t "Sounds go in your game's {b}audio{/b} folder. In [TIMBERPY_NAME]: your game, then {b}audio{/b} under Open Folder."
    t "You can use .ogg, .mp3, .wav, or .opus files. The starter pack has a song and four sound effects."
    t thinking "Like pictures, the file name becomes the name in your script. {b}boop.wav{/b} is just {b}boop{/b}."
    t "So use lowercase file names with no spaces. Underscores are fine, like {b}lunch_break{/b}."

    show screen code_card(example("l9_play"), _("Music and sound effects"))

    t happy "{b}play music{/b} plays a song, and keeps looping it until you stop it or play another one."
    t "{b}play sound{/b} plays a sound effect once."
    t "And {b}stop music{/b} stops the song. Add {b}fadeout{/b} and a number of seconds to fade it out gently."
    t thinking "{b}fadein{/b} works on play music too, so the song doesn't start with a jump-scare."

    show screen code_card(example("l9_full"), _("A whole script.rpy"))

    t happy "Here's my quiz. A sound inside a menu choice plays only when the player picks that choice."
    t "Players can change the volume in your game's Preferences, separately for music and sound."

    hide screen code_card
    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Click Open the starter pack (below). Copy the sounds from its audio folder."),
        _("In [TIMBERPY_NAME], click your game, then audio under Open Folder. Paste the sounds there."),
        _("Start some music with play music, and stop it later with stop music fadeout 2.0."),
        _("Add at least two sound effects with play sound, like a ding for a right answer."),
        _("Save, then Play My Game, with your sound on."),
        ], tip=_("Using your own sounds? Only use ones you made or have permission to use. Free sound sites list the license for each sound."),
        extra_button=STARTER_PACK_BUTTON)

    if not _return:
        jump lesson_9_explain

    t excited "Your game has a soundtrack! It's practically a movie. With a whoosh."
    t happy "Next up: making your game look like {i}yours{/i}. Title, colors, fonts."

    $ lesson_done("lesson_9")
    return
