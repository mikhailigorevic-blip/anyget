# -*- mode: python ; coding: utf-8 -*-
# Спека однофайлового бинарника anyget (PyInstaller).
# Одинакова для macOS / Linux / Windows: datas заданы кортежами,
# платформенных разделителей путей нет.
# upx=False осознанно: UPX — главный источник ложных срабатываний АВ.


a = Analysis(
    ['entry.py'],
    pathex=[],
    binaries=[],
    datas=[('anyget/backends', 'anyget/backends'), ('anyget/web', 'anyget/web')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='anyget',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
