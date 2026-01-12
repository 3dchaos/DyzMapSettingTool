@echo off
chcp 65001 >nul
echo ========================================
echo 地图属性设置工具 - 构建脚本
echo ========================================
echo.

echo 正在检查Python环境...
python --version
if errorlevel 1 (
    echo 错误：未找到Python环境！
    echo 请先安装Python 3.7或更高版本。
    pause
    exit /b 1
)

echo.
echo 正在执行构建脚本...
python build.py

if errorlevel 1 (
    echo.
    echo ❌ 构建失败！
    pause
    exit /b 1
) else (
    echo.
    echo ✅ 构建成功！
    echo.
    echo 📂 输出文件在 dist/ 目录中
echo 📄 主程序：典狱长传奇地图属性管理.exe
echo 📄 启动脚本：启动程序.bat
echo.
echo 💡 使用说明：
echo 1. 将dist目录中的所有文件复制到目标位置
echo 2. 双击"启动程序.bat"或"典狱长传奇地图属性管理.exe"运行程序
    echo.
    pause
)
