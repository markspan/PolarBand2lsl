# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['PolarGUI.py'],
    pathex=[],
    binaries=[],
    datas=[('splash.png', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

splash = Splash(
    'splash.png',
    binaries=a.binaries,
    datas=a.datas,
    text_pos=None,
    text_size=12,
    minify_script=True,
    always_on_top=True,
)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    splash,
    splash.binaries,
    [],
    name='PolarGUI',
    debug=False,
    strip=False,
    upx=False,
    console=True,
    icon='icon.png',
)

