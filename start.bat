@echo off
cd /d "%~dp0"
echo.
echo ╔══════════════════════════════════════╗
echo ║      ClusterForge wird vorbereitet    ║
echo ╚══════════════════════════════════════╝
echo.
echo Installiere Abhängigkeiten (einmalig)...
uv pip install -r requirements.txt
echo.
echo ╔══════════════════════════════════════╗
echo ║        ClusterForge wird gestartet   ║
echo ╚══════════════════════════════════════╝
echo.
uvicorn clusterforge.main:app --reload --host 0.0.0.0 --port 8000