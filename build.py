#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
地图属性设置工具 - 构建脚本
用于将Python程序打包成exe文件
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def check_pyinstaller():
    """检查PyInstaller是否已安装"""
    try:
        import PyInstaller
        print("✅ PyInstaller已安装")
        return True
    except ImportError:
        print("❌ PyInstaller未安装，正在安装...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller安装成功")
            return True
        except subprocess.CalledProcessError:
            print("❌ PyInstaller安装失败")
            return False

def clean_build():
    """清理构建文件"""
    print("🧹 清理构建文件...")
    dirs_to_clean = ["build", "dist", "__pycache__"]
    files_to_clean = ["*.spec"]
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  删除目录: {dir_name}")
    
    for pattern in files_to_clean:
        for file in Path(".").glob(pattern):
            file.unlink()
            print(f"  删除文件: {file}")

def build_exe():
    """构建exe文件"""
    print("🔨 开始构建exe文件...")
    
    # 检查是否存在spec文件
    if os.path.exists("典狱长传奇地图属性管理.spec"):
        print("  使用spec配置文件构建...")
        cmd = ["pyinstaller", "典狱长传奇地图属性管理.spec"]
    else:
        print("  使用默认配置构建...")
        # PyInstaller命令参数
        cmd = [
            "pyinstaller",
            "--onefile",                    # 打包成单个exe文件
            "--windowed",                   # 不显示控制台窗口
            "--name=典狱长传奇地图属性管理",  # 设置exe文件名（与界面名称一致）
            "--icon=dyzchaxun.ico",        # 设置图标
            "--add-data=dyzchaxun.ico;.",  # 包含图标文件
            "--hidden-import=tkinter",      # 确保包含tkinter
            "--hidden-import=tkinter.ttk",  # 确保包含ttk
            "--hidden-import=tkinter.filedialog",  # 确保包含filedialog
            "--hidden-import=tkinter.messagebox",  # 确保包含messagebox
            "--clean",                      # 清理临时文件
            "map_editor.py"                 # 主程序文件
        ]
    
    try:
        subprocess.check_call(cmd)
        print("✅ 构建成功！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 构建失败: {e}")
        return False

def copy_files():
    """复制必要文件到dist目录"""
    print("📁 复制必要文件...")
    
    dist_dir = Path("dist")
    if not dist_dir.exists():
        print("❌ dist目录不存在")
        return False
    
    # 需要复制的文件
    files_to_copy = [
        "README.md",
        "使用说明.md",
        "requirements.txt",
        "start.bat"
    ]
    
    for file_name in files_to_copy:
        if os.path.exists(file_name):
            shutil.copy2(file_name, dist_dir)
            print(f"  复制: {file_name}")
    
    # 复制测试目录
    if os.path.exists("测试服务端目录"):
        test_dir = dist_dir / "测试服务端目录"
        if test_dir.exists():
            shutil.rmtree(test_dir)
        shutil.copytree("测试服务端目录", test_dir)
        print("  复制: 测试服务端目录")
    
    return True

def create_installer_script():
    """创建安装脚本"""
    print("📝 创建安装脚本...")
    
    installer_content = '''@echo off
chcp 65001 >nul
echo ========================================
echo 典狱长传奇地图属性管理 v1.0
echo ========================================
echo.
echo 正在启动程序...
echo.

if exist "典狱长传奇地图属性管理.exe" (
    start "" "典狱长传奇地图属性管理.exe"
) else (
    echo 错误：找不到主程序文件！
    echo 请确保"典狱长传奇地图属性管理.exe"在当前目录中。
    pause
)
'''
    
    with open("dist/启动程序.bat", "w", encoding="utf-8") as f:
        f.write(installer_content)
    
    print("  创建: 启动程序.bat")

def main():
    """主函数"""
    print("🚀 地图属性设置工具 - 构建脚本")
    print("=" * 50)
    
    # 检查PyInstaller
    if not check_pyinstaller():
        return False
    
    # 清理构建文件
    clean_build()
    
    # 构建exe
    if not build_exe():
        return False
    
    # 复制文件
    if not copy_files():
        return False
    
    # 创建启动脚本
    create_installer_script()
    
    print("\n" + "=" * 50)
    print("🎉 构建完成！")
    print("📂 输出目录: dist/")
    print("📄 主程序: 典狱长传奇地图属性管理.exe")
    print("📄 启动脚本: 启动程序.bat")
    print("\n💡 使用说明:")
    print("1. 将dist目录中的所有文件复制到目标位置")
    print("2. 双击'启动程序.bat'或'地图属性设置工具.exe'运行程序")
    print("3. 程序会自动检测MapInfo.txt文件")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ 构建失败，请检查错误信息")
        sys.exit(1)
