@echo off
title RutaSur API
cd /d "%~dp0"

rem --- Python ---
set "PY=py -3"
%PY% --version >nul 2>&1
if errorlevel 1 set "PY=python"
%PY% --version >nul 2>&1
if errorlevel 1 goto sin_python

rem --- Entorno virtual y dependencias (solo la primera vez) ---
set "VPY=venv\Scripts\python.exe"
"%VPY%" --version >nul 2>&1
if not errorlevel 1 goto dependencias
echo Creando entorno virtual...
%PY% -m venv --clear venv
if errorlevel 1 goto error

:dependencias
"%VPY%" -c "import django, rest_framework, pymysql, cryptography, dotenv" >nul 2>&1
if not errorlevel 1 goto config
echo Instalando dependencias...
"%VPY%" -m pip install -r requirements.txt
if errorlevel 1 goto error

rem --- Credenciales de MySQL ---
:config
if not exist .env copy .env.example .env >nul
findstr /c:"tu_password_mysql" .env >nul
if errorlevel 1 goto base
echo.
echo Escribe tu usuario y clave de MySQL en DB_USER y DB_PASSWORD.
echo Guarda el archivo y cierra el Bloc de notas para continuar.
start /wait notepad .env
findstr /c:"tu_password_mysql" .env >nul
if not errorlevel 1 goto config

rem --- Base de datos, tablas y datos de prueba ---
:base
echo Preparando la base de datos...
"%VPY%" -c "import os, pymysql; from dotenv import load_dotenv; load_dotenv('.env'); e = os.getenv; c = pymysql.connect(host=e('DB_HOST'), port=int(e('DB_PORT')), user=e('DB_USER'), password=e('DB_PASSWORD')); c.cursor().execute('CREATE DATABASE IF NOT EXISTS ' + e('DB_NAME') + ' CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')"
if errorlevel 1 goto error_mysql
"%VPY%" manage.py migrate --fake-initial
if errorlevel 1 goto error
"%VPY%" manage.py shell -c "import sys; from taller.models import Cliente, CategoriaServicio; sys.exit(0 if Cliente.objects.exists() or CategoriaServicio.objects.exists() else 1)" >nul 2>&1
if not errorlevel 1 goto servidor
"%VPY%" manage.py loaddata datos_iniciales
if errorlevel 1 goto error

:servidor
echo.
echo API en http://127.0.0.1:8000/api/clientes/
echo Para detenerla presiona CTRL+C o cierra esta ventana.
echo.
start "" /min cmd /c "timeout /t 4 /nobreak >nul & start http://127.0.0.1:8000/api/clientes/"
"%VPY%" manage.py runserver
pause
exit /b

:sin_python
echo No se encontro Python. Instala Python 3.10 o superior y marca "Add to PATH".
pause
exit /b 1

:error_mysql
echo.
echo No se pudo conectar a MySQL. Revisa que el servicio este encendido
echo y que DB_USER y DB_PASSWORD esten bien en el archivo .env
pause
exit /b 1

:error
echo.
echo Algo fallo. Revisa el mensaje de arriba.
pause
exit /b 1
