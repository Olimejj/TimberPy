# Copyright 2004-2026 Tom Rothamel <pytom@bishoujo.us>
#
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation files
# (the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify, merge,
# publish, distribute, sublicense, and/or sell copies of the Software,
# and to permit persons to whom the Software is furnished to do so,
# subject to the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
# LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
# OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
# WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

screen about:

    # timberpy: About screen rewritten to lead with TimberPy and credit Ren'Py.
    # Upstream showed the Ren'Py logo and version here.
    $ engine_version = renpy.version_only.rsplit(".", 1)[0]

    frame:
        style_group "l"
        style "l_root"

        window:
            xfill True

            has vbox xfill True

            null height 10

            text "[TIMBERPY_NAME!q]" xalign 0.5 bold True size 40

            null height 20

            text _("[TIMBERPY_NAME!q] is a classroom reskin of Ren'Py [engine_version!q], the open-source visual novel engine. Thank you to its creators and contributors.") xalign 0.5 text_align 0.5 xmaximum 600

            null height 20

            # Hidden on installs with Ren'Py's no_launcher_links.txt opt-out.
            if TIMBERPY_SHOW_SUPPORT_LINK and not interface.NO_LAUNCHER_LINKS:
                textbutton _("Support the original project") action OpenURL(interface.get_sponsor_url()) xalign 0.5

            textbutton _("View license") action interface.OpenLicense() xalign 0.5

    textbutton _("Return") action Jump("front_page") style "l_left_button"

label about:
    call screen about

