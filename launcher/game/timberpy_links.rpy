# timberpy: the launcher identifies itself as TimberPy, not Ren'Py.
#
# This file is ours (not upstream Ren'Py). NO_LAUNCHER_LINKS is Ren'Py's own
# switch (normally turned on by a no_launcher_links.txt file in the SDK). It
# hides the "Ren'Py Website" footer link and the sponsor message, whatever
# the sponsor preference says, and makes Documentation open the docs bundled
# with the SDK (works offline).
#
# Ren'Py is credited on the About screen instead (about.rpy), with an
# optional support link (TIMBERPY_SHOW_SUPPORT_LINK in timberpy_brand.rpy).
# The footer's version link is relabelled "About TimberPy" in
# timberpy_wording.rpy.

init 2 python:
    interface.NO_LAUNCHER_LINKS = True
