from setuptools import setup

APP = ['main.py']  # Your main Python script
DATA_FILES = [
    ('', [  # Empty string for the current directory
        'default.png',
        'clicked.png',
        'bomb.png',
        'Final.png',
        '65646f2da145591cf2d3318d7bf854a6.jpg',
        'password.png',
        'start.png',
        'start_button.png'
    ])
]

OPTIONS = {
    'argv_emulation': True,
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
