# The tutorial starts here.

# Skip the usual title screen and go straight to the lesson list.
label main_menu:
    return

label start:
    scene bg forest

label lesson_list:
    stop music fadeout 1.0
    window hide
    hide twolf
    hide screen code_card
    call screen lesson_hub
    call expression _return
    if all_lessons_done() and not persistent.certificate_given:
        call tutorial_finished
    jump lesson_list
