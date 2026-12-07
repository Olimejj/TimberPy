# timberpy: turn off Ren'Py's built-in self-updater.
#
# This file is ours (not upstream Ren'Py). Ren'Py's updater would install a
# fresh upstream Ren'Py, replacing the timberpy launcher. Students get
# updates as a new timberpy download instead.
#
# - ability.can_update (set by upstream at init 1) hides the "update" link
#   at the bottom of the launcher and the update options in Preferences.
# - daily_update_check stops the launcher contacting the update server on
#   start. Upstream turns it on in an init block at level 0, so we turn it
#   off afterwards, at level 2, on every start.

init 2 python:
    ability.can_update = False
    persistent.daily_update_check = False
