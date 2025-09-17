@echo off
echo === Iniciando o Servidor do Sistema de Vendas ===
echo.

:: Verificar se o ambiente virtual existe
if not exist "venv\Scripts\activate.bat" (
    echo Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo Erro ao criar ambiente virtual.
        pause
        exit /b 1
    )
)

:: Ativar o ambiente virtual
echo Ativando ambiente virtual...
call venv\Scripts\activate.bat

:: Verificar se as dependências estão instaladas
if not exist "venv\Lib\site-packages\fastapi" (
    echo Instalando dependências...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Erro ao instalar dependências.
        pause
        exit /b 1
    )
)

:: Iniciar o servidor
echo.
echo Iniciando o servidor FastAPI...
echo Para parar o servidor, pressione Ctrl+C
echo.
uvicorn app:app --reload

:: Em caso de erro
if errorlevel 1 (
    echo Erro ao iniciar o servidor.
    pause
)
