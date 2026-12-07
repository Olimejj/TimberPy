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
