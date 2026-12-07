# timberpy: friendlier launcher wording.
#
# This file is ours (not upstream Ren'Py). It uses Ren'Py's translation
# system to replace English text in the launcher without editing the screens:
# each `old` is the exact upstream text, and `new` is what students see.
# "None" is Ren'Py's name for the base (English) language. Other launcher
# languages keep upstream's own translations.
#
# Rules:
# - `old` must match the upstream string exactly, or it silently does
#   nothing. scripts/check-wording.py checks this.
# - Keep [substitutions] such as [project_name!q] the same as in `old`.
# - Use [TIMBERPY_NAME] rather than writing the product name.
# - Keep Ren'Py terms students will learn (labels, screens, script.rpy...).

translate None strings:

    # Main screen ############################################################

    old "PROJECTS:"
    new "MY GAMES"

    old "+ Create New Project"
    new "+ New Game"

    old "Launch Project"
    new "Play My Game"

    old "Tutorials"
    new "Learn"

    old "Tutorial"
    new "Start Here: Tutorial"

    old "The Question"
    new "Example Game: The Question"

    old "Active Project"
    new "Selected Game"

    old "Open Directory"
    new "Open Folder"

    old "Open project"
    new "Open whole game in editor"

    old "Actions"
    new "Tools"

    # Tools ##################################################################

    old "Navigate Script"
    new "Find in My Script"

    old "Check Script (Lint)"
    new "Check for Mistakes"

    old "Run Testcases"
    new "Run Tests"

    old "Change/Update GUI"
    new "Change Game Look (GUI)"

    old "Change Theme"
    new "Change Color Theme"

    old "Delete Persistent"
    new "Reset Saved Data"

    old "Force Recompile"
    new "Rebuild Everything"

    old "Build Distributions"
    new "Package for Sharing"

    old "Web"
    new "Web (play in browser)"

    old "Generate Translations"
    new "Translate My Game"

    old "Extract Dialogue"
    new "Export Dialogue"

    # Status messages ########################################################

    old "Checking script for potential problems..."
    new "Checking your game for mistakes..."

    old "Deleting persistent data..."
    new "Resetting saved data..."

    old "Recompiling all rpy files into rpyc files..."
    new "Rebuilding all your script files..."

    # New game ###############################################################

    old "Please enter the name of your project:"
    new "What's your game called?"

    old "PROJECT NAME"
    new "GAME NAME"

    old "The project name may not be empty."
    new "Your game needs a name!"

    old "[project_name!q] already exists. Please choose a different project name."
    new "There's already a game called [project_name!q]. Try another name."

    old "[project_dir!q] already exists. Please choose a different project name."
    new "There's already a game folder called [project_dir!q]. Try another name."

    old "Please select a template project to use."
    new "Pick a game to start from."

    # Folder picker ##########################################################

    old "Select Projects Directory"
    new "Choose where to keep your games"

    old "No directory was selected, but one is required."
    new "Please choose a folder to keep your games in."

    old "The selected directory is not writable."
    new "[TIMBERPY_NAME] can't save in that folder. Please choose another one."

    # Packaging ##############################################################

    old "Build Distributions: [project.current.display_name!q]"
    new "Package for Sharing: [project.current.display_name!q]"

    old "Errors were detected when running the project. Please ensure the project runs without errors before building distributions."
    new "Your game has errors. Use \"Check for Mistakes\" to find them, then try again."

    # Settings ###############################################################

    old "Launcher Preferences"
    new "Settings"

    old "Projects Directory:"
    new "Games folder:"

    old "Text Editor:"
    new "Code editor:"

    old "Default theme"
    new "Light theme"

    old "Large fonts"
    new "Bigger text"

    old "{#in language font}Start using Ren'Py in [lang_name]"
    new "{#in language font}Start using [TIMBERPY_NAME] in [lang_name]"

    # Everywhere #############################################################

    old "Return"
    new "Back"

    # "Ren'Py" meaning this program ##########################################
    # Messages that mean "the program you're using" say [TIMBERPY_NAME].
    # Ones about Ren'Py itself (versions, update channels, docs, website, the
    # VS Code Ren'Py extension) are left as upstream wrote them.

    old "Ren'Py is scanning the project..."
    new "[TIMBERPY_NAME] is scanning your game..."

    old "Scanning Ren'Py files..."
    new "Scanning your script files..."

    old "Ren'Py has set the projects directory to:"
    new "[TIMBERPY_NAME] will keep your games in:"

    old "Ren'Py is running from a read only folder. Some functionality will not work."
    new "[TIMBERPY_NAME] is running from a folder it can't save in, so some features won't work. Try copying the [TIMBERPY_NAME] folder somewhere else, like Documents."

    old "Open Ren'Py SDK Directory"
    new "Open [TIMBERPY_NAME] Folder"

    old "A text editor is the program you'll use to edit Ren'Py script files. Here, you can select the editor Ren'Py will use. If not already present, the editor will be automatically downloaded and installed."
    new "A code editor is the program you use to write your game's script files. Pick the one [TIMBERPY_NAME] should open. If it isn't installed yet, it will be downloaded and installed for you."

    old "Prevents Ren'Py from opening a text editor."
    new "[TIMBERPY_NAME] won't open a code editor."

    old "Building distributions failed:\n\nThe project is the Ren'Py Tutorial, which can't be distributed outside of Ren'Py. Consider using The Question as a test project."
    new "The tutorial can't be packaged for sharing. Try packaging one of your own games, or The Question."

    old "Ren'Py is extracting dialogue...."
    new "[TIMBERPY_NAME] is exporting dialogue..."

    old "Ren'Py has finished extracting dialogue. The extracted dialogue can be found in dialogue.[persistent.dialogue_format] in the base directory."
    new "Dialogue exported! You'll find it in dialogue.[persistent.dialogue_format] in your game's folder."

    old "Ren'Py is generating translations...."
    new "[TIMBERPY_NAME] is creating translation files..."

    old "Ren'Py has finished generating [language] translations."
    new "Done! [TIMBERPY_NAME] created the [language] translation files."

    old "Ren'Py is extracting string translations..."
    new "[TIMBERPY_NAME] is extracting string translations..."

    old "Ren'Py has finished extracting [language] string translations."
    new "[TIMBERPY_NAME] has finished extracting [language] string translations."

    old "Ren'Py is merging string translations..."
    new "[TIMBERPY_NAME] is merging string translations..."

    old "Ren'Py has finished merging [language] string translations."
    new "[TIMBERPY_NAME] has finished merging [language] string translations."

    old "To build Android packages, please download RAPT, unzip it, and place it into the Ren'Py directory. Then restart the Ren'Py launcher."
    new "To build Android packages, please download RAPT, unzip it, and place it into the [TIMBERPY_NAME] folder. Then restart [TIMBERPY_NAME]."

    old "To build iOS packages, please download renios, unzip it, and place it into the Ren'Py directory. Then restart the Ren'Py launcher."
    new "To build iOS packages, please download renios, unzip it, and place it into the [TIMBERPY_NAME] folder. Then restart [TIMBERPY_NAME]."

    # Footer and About ########################################################
    # The footer is: Documentation, About TimberPy, settings, quit.
    # (The Ren'Py Website and sponsor links are hidden by timberpy_links.rpy.)

    old "[interface.version]"
    new "About [TIMBERPY_NAME]"

    old "preferences"
    new "settings"

    old "Information about creating a custom theme can be found {a=[skins_url]}in the Ren'Py Documentation{/a}."
    new "{a=[skins_url]}Learn how to create a custom theme{/a}"

    # Code editor choices ####################################################
    # Keep the extension id (renpy.language-renpy): students need it to
    # install script support.

    old "A modern editor with many extensions including advanced Ren'Py integration."
    new "A code editor with dialogue highlighting and script editing tools."

    old "A modern editor with many extensions including advanced Ren'Py integration.\n{a=jump:reinstall_vscode}Upgrade Visual Studio Code to the latest version.{/a}"
    new "A code editor with dialogue highlighting and script editing tools.\n{a=jump:reinstall_vscode}Upgrade Visual Studio Code to the latest version.{/a}"

    old "Uses a copy of Visual Studio Code that you have installed outside of Ren'Py. It's recommended you install the renpy.language-renpy extension to add support for Ren'Py files."
    new "Uses Visual Studio Code if it's already installed on this computer. Install the renpy.language-renpy extension so it understands your game's script files."

    old "Uses a copy of VSCodium that you have installed outside of Ren'Py. It's recommended you install the renpy.language-renpy extension to add support for Ren'Py files."
    new "Uses VSCodium if it's already installed on this computer. Install the renpy.language-renpy extension so it understands your game's script files."

    old "Invokes the editor your operating system has associated with .rpy files."
    new "Opens script files with your computer's default program for .rpy files."

    old "You are using an old version of the Ren'Py Language support for Visual Studio Code. Would you like to upgrade?"
    new "Your Visual Studio Code script support is out of date. Would you like to upgrade it?"
