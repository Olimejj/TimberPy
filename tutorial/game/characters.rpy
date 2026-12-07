# Characters.

# T-Wolf, the tutorial guide. image="twolf" lets a line like
#     t excited "Let's go!"
# switch T-Wolf's picture to "twolf excited" while saying the line.
define t = Character("[TWOLF_NAME]", image="twolf", color="#f5a524")

# T-Wolf's pictures live in images/ ("twolf happy.svg" and friends).
# Placeholder art for now, drawn by scripts/make-placeholders.py.
transform twolf_spot:
    xalign 0.92 yalign 1.0 zoom 0.8

# Demo characters for Lesson 2 (prefixed demo_ so they can't clash with
# anything the tutorial itself uses).
define demo_j = Character("Jordan", color="#7fc8f8")
define demo_s = Character("Sam", color="#c9a7ff")
