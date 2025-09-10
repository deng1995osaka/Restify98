from setuptools import setup

APP = ['main.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': False,
    'packages': ['tkinter'],
    'includes': ['screen_timer', 'rest_screen', 'win98_style'],
    'plist': {
        'CFBundleName': "20min休息提醒",
        'CFBundleDisplayName': "20min休息提醒",
        'LSBackgroundOnly': False,
        'LSUIElement': False,
    }
}

setup(
    app=APP,
    name="20min休息提醒",
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
) 