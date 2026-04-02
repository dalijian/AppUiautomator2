@echo off

REM 如果已有 venv 文件夹，先删除
IF EXIST .venv (
    echo 🗑️ 删除旧的 venv 环境...
    rmdir /s /q .venv
)

REM 创建新的虚拟环境
echo ⚙️ 创建新的 venv 环境...
python -m venv .venv

REM 激活虚拟环境
call venv\Scripts\activate

REM 升级 pip
REM pip install --upgrade pip

REM 安装依赖
pip install -r requirements.txt

echo ✅ 环境已准备好！运行服务：

