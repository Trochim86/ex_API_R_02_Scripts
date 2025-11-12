@echo off
chcp 65001 >nul
REM ===============================================================================
REM Generator Dokumentacji Revit API - Plik uruchomieniowy
REM ===============================================================================

echo.
echo ===============================================================================
echo   Generator Dokumentacji Revit API
echo ===============================================================================
echo.

REM Sprawdź czy Python jest dostępny
where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [INFO] Znaleziono Python - uruchamiam generator Python...
    echo.
    python generate_docs.py
    goto :END
)

REM Sprawdź czy python3 jest dostępny
where python3 >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [INFO] Znaleziono Python3 - uruchamiam generator Python...
    echo.
    python3 generate_docs.py
    goto :END
)

REM Jeśli nie ma Pythona, użyj PowerShell
echo [INFO] Python nie znaleziony - uruchamiam generator PowerShell...
echo.
powershell -ExecutionPolicy Bypass -File generate_docs.ps1

:END
echo.
echo ===============================================================================
echo   Zakończono generowanie dokumentacji
echo ===============================================================================
echo.
echo Dokumentacja została wygenerowana w katalogu: DOCS\
echo.
pause
