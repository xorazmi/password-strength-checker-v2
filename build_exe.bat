@echo off
setlocal

echo [*] Building Password Strength Checker GUI EXE...
python -m pip install --upgrade pyinstaller
python -m PyInstaller --noconfirm --clean --windowed --onefile --name PasswordStrengthCheckerGUI gui_app.py

echo.
echo [+] Build finished. EXE path:
echo     dist\PasswordStrengthCheckerGUI.exe
endlocal
