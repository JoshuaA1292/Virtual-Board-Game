# my_game.spec
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],  # Your script name
    pathex=[],
    binaries=[],
    datas=[('default.png', '.'),
           ('clicked.png', '.'),
           ('bomb.png', '.'),
           ('Final.png', '.'),
           ('65646f2da145591cf2d3318d7bf854a6.jpg', '.'),
           ('password.png', '.'),
           ('start.png', '.'),
           ('start_button.png', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='my_game',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,  # Change to False if you don't want the console window to appear
)
