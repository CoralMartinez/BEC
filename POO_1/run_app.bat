@echo off
echo.
echo ========================================
echo   Sistema de Donaciones y Voluntariado
echo ========================================
echo.
echo Iniciando aplicacion Flask...
echo.

cd /d "C:\Users\samal\Desktop\POO"

rem Verificar si existe el entorno virtual
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: No se encontro el entorno virtual de Python
    echo Por favor, asegurate de que el entorno virtual este configurado
    pause
    exit /b 1
)

rem Ejecutar la aplicacion
echo Ejecutando servidor Flask...
echo.
echo La aplicacion estara disponible en: http://localhost:5000
echo.
echo Presiona Ctrl+C para detener el servidor
echo.

".venv\Scripts\python.exe" APP.py

echo.
echo Aplicacion detenida.
pause
