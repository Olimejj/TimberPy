# Names used throughout the tutorial, in one place.
#
# TIMBERPY_NAME must match TIMBERPY_NAME in launcher/game/timberpy_brand.rpy
# (the tutorial is a separate Ren'Py project, so it can't read that file).
# It runs at init -10.
#
# On a rename, also update config.name in options.rpy, which Ren'Py reads
# before any init code runs, so it can't use this constant.

init -10 python:
    TIMBERPY_NAME = "timberpy"
    TWOLF_NAME = "T-Wolf"
