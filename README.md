# Gestor de Biblioteca (Flask MVC)

Pequeña aplicación en Flask con estructura MVC para gestionar libros.

Instrucciones rápidas:

1. Crear y activar un entorno virtual (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```powershell
python run.py
```

La aplicación por defecto usa SQLite (`biblioteca.db`) en la raíz del proyecto.

Conexión a MySQL y migraciones
--------------------------------

1. Copie `.env.example` a `.env` y configure `DATABASE_URL` con su cadena de conexión MySQL:

```text
DATABASE_URL=mysql+pymysql://USER:PASS@HOST:PORT/DBNAME
```

2. Instalar dependencias (incluye `PyMySQL` y `Flask-Migrate`):

```powershell
pip install -r requirements.txt
```

3. Inicializar directorio de migraciones y crear la primera migración:

```powershell
setx FLASK_APP run.py
flask db init
flask db migrate -m "Create books table"
flask db upgrade
```

Nota: En PowerShell use `setx` para definir `FLASK_APP` persistente en la sesión o `set` para la sesión actual:

```powershell
$env:FLASK_APP = 'run.py'
flask db migrate -m "Create books table"
flask db upgrade
```

