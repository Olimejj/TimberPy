# The starter pack: practice pictures and sounds students copy into their own
# games (Lessons 7-9). Files live in game/starter_pack/ and are made by
# scripts/make-placeholders.py and scripts/make-sounds.py.
#
# The tutorial uses the same files under the same names students get in
# their own games: "show jordan happy", "scene bg classroom",
# "play sound boop", and so on.

init -100 python:
    config.image_directories.append("starter_pack/images")
    config.audio_directories.append("starter_pack/audio")

init python:
    import os
    import subprocess
    import sys

    def starter_pack_path():
        return os.path.join(config.gamedir, "starter_pack")

    def open_starter_pack():
        """Open the starter pack folder in the computer's file browser."""
        path = starter_pack_path()
        try:
            if renpy.windows:
                os.startfile(path)
            elif renpy.macintosh:
                subprocess.Popen(["open", path])
            else:
                subprocess.Popen(["xdg-open", path])
        except Exception:
            renpy.notify(_("Couldn't open the folder. It's here: ") + path)

    # The button the "Your turn!" checklist shows for lessons that use the pack.
    STARTER_PACK_BUTTON = (_("Open the starter pack"), Function(open_starter_pack))
