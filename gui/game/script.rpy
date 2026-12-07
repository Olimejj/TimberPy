# The script of your game goes in this file.

# Characters are declared ("defined") here. The color changes the color of
# the character's name in the dialogue box.

define t = Character("T-Wolf", color="#f5a524")


# The game starts here.

label start:

    # Lines of dialogue. The "t" at the front means T-Wolf is talking.

    t "Hey, it works! You just made a brand-new game."

    t "Right now it's just me, talking on a black screen. Let's fix that."

    # A line with no character in front is the narrator.

    "Open the tutorial to learn how to make this game your own."

    # This ends the game.

    return
