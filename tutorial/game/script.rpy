# The tutorial starts here.

# Skip the usual title screen and go straight to the lesson list.
label main_menu:
    return

label start:
    scene bg forest

label lesson_list:
    window hide
    hide twolf
    hide screen code_card
    call screen lesson_hub
    call expression _return
    jump lesson_list
