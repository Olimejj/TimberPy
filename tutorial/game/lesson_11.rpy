# Lesson 11: Share It.
# Goal: the student checks their game, builds a package for Windows (and
# others), and knows how a friend opens it. Ends with a certificate when
# every lesson is done.

default persistent.certificate_name = ""
default persistent.certificate_given = False

label lesson_11:
    scene bg forest with dissolve
    show twolf happy at twolf_spot with dissolve

    t "Lesson 11: sharing your game!"
    t excited "You made a real game. Time for other people to play it. Nervous? Same. Let's do it anyway."

label lesson_11_explain:
    t happy "Step one: click {b}Check for Mistakes{/b}. Fix anything it finds."
    t thinking "Then play your game all the way through at least once, down every path. You'd be amazed what hides in the ending you never picked."

    show screen code_card(example("l11_version"), _("Before each release"))

    t happy "Step two: give it a version number in options.rpy. Change it every time you share an update."
    hide screen code_card

    t "Step three: click {b}Package for Sharing{/b}. Under {b}Build Packages{/b}, check the computers your friends use."
    t "{b}PC: Windows and Linux{/b} covers most people. Add {b}Macintosh{/b} if you have Mac friends."
    t happy "Click {b}Build{/b} and wait. When it's done, [TIMBERPY_NAME] opens a folder ending in {b}-dists{/b}, next to your game's folder."
    t excited "Inside is a .zip file. That's your game! Send it by USB drive, Google Drive, or however your class shares files."

    t thinking "Your friend unzips it and double-clicks the game. On Windows, that's the .exe file."
    t oops "Windows might say {i}Windows protected your PC{/i}. That's normal for games that aren't from a store."
    t happy "Click {b}More info{/b}, then {b}Run anyway{/b}. Only do that for games from people you trust, like you."

    t "Want it playable in a web browser instead? Click {b}Web (play in browser){/b}, then {b}Build and Open in Browser{/b}."
    t thinking "The first time, it needs to download a helper. Ask your teacher if the school network blocks it."
    t happy "And {b}Upload to itch.io{/b}, on the Package for Sharing screen, can put it on the web for anyone to play. Ask your teacher first."
    t "One last thing: the Shift+O console is turned off in packaged games. Players can't cheat. Probably."

    t excited "Your turn!"

    window hide
    call screen your_turn([
        _("Click Check for Mistakes and fix anything it finds."),
        _("Play your game through every path at least once."),
        _("Set config.version in options.rpy."),
        _("Click Package for Sharing, check PC: Windows and Linux, and click Build."),
        _("Find the .zip in the folder that opens, and give it to a friend (or your teacher) to play."),
        ], tip=_("Making changes later? Bump the version, build again, and share the new zip."))

    if not _return:
        jump lesson_11_explain

    t excited "You shipped a game! Someone else can play something {i}you{/i} made. That's huge."

    $ lesson_done("lesson_11")

    if not all_lessons_done():
        t happy "Some lessons on the list still don't have a Done! check. Finish them, and there's a surprise waiting."

    return

## Shown once, back on the lesson list, when every lesson is done
## (see script.rpy).
label tutorial_finished:
    scene bg forest with dissolve
    show twolf excited at twolf_spot with dissolve

    t excited "Wait... that's every lesson. You finished the whole tutorial!"
    t happy "That calls for a certificate. What name should go on it?"

    $ persistent.certificate_name = renpy.input(_("Your name for the certificate:"), default=persistent.certificate_name, length=30).strip() or _("A Very Good Game Developer")

    window hide
    call screen certificate

    t excited "Congratulations, [persistent.certificate_name!q]. Now go make something weird and wonderful."
    t happy "And if you ever get stuck, I'm right here on the lesson list. Awoooo!"
    $ persistent.certificate_given = True
    return


## The end-of-tutorial certificate. Click anywhere to continue.
screen certificate():
    modal True

    # Clicking anywhere continues.
    button:
        xfill True
        yfill True
        background Solid("#000000cc")
        action Return()

    frame:
        xalign 0.5
        yalign 0.45
        xsize 900
        padding (10, 10)
        background Solid("#f5a524")

        frame:
            xfill True
            padding (50, 34)
            background Solid("#faf8f3")

            vbox:
                xfill True
                spacing 18

                text _("Certificate of Awesome") style "tut_title" color "#23634a" size 48 xalign 0.5
                text _("This certifies that") style "tut_text" color "#2b3530" xalign 0.5
                text "[persistent.certificate_name!q]" style "tut_title" color "#a14b08" size 44 xalign 0.5 text_align 0.5
                text _("finished every lesson of the [TIMBERPY_NAME] tutorial, and made a real game.") style "tut_text" color "#2b3530" xalign 0.5 text_align 0.5
                null height 6
                text _("Signed, [TWOLF_NAME] (official mascot, unofficial game critic)") style "tut_small" color "#5e636a" xalign 0.5
                text _("Click anywhere to continue.") style "tut_small" color "#8a918c" xalign 0.5
