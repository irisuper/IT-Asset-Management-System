@echo off
chcp 65001 >nul
echo ========================================
echo   IT资产管理系统 - 后端服务
echo ========================================
echo.

:: 1. 修正路径：直接切换到当前脚本所在的绝对目录
cd /d "%~dp0"

echo 启动后端服务器
echo 后端地址:http://0.0.0.0:8000
echo API文档:/docs
echo.

:: 2. 优先使用项目虚拟环境；虚拟环境损坏或不可用时回退到系统 Python
set "PYTHON_CMD=%~dp0venv\Scripts\python.exe"
if exist "%PYTHON_CMD%" (
    "%PYTHON_CMD%" -c "import sys" >nul 2>&1
    if errorlevel 1 (
        echo [警告] 项目虚拟环境不可用，改用系统 Python 启动。
        set "PYTHON_CMD=python"
    )
) else (
    echo [警告] 未找到项目虚拟环境，改用系统 Python 启动。
    set "PYTHON_CMD=python"
)

"%PYTHON_CMD%" -m uvicorn main:app --host 0.0.0.0 --port 8000

pause
