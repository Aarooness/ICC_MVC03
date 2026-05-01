<<<<<<< HEAD
# Flask MVC con MySQL

Aplicación de ejemplo en Flask usando el patrón MVC, con carpetas `repositories` y `services`.

## Requisitos

- Python 3.11+ o compatible
- MySQL instalado y en ejecución

## Configuración de la base de datos

1. Crear la base de datos en MySQL:

```sql
CREATE DATABASE flask_mvc_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Configurar la variable de entorno `DATABASE_URI` si desea personalizar la conexión:

```powershell
$env:DATABASE_URI = "mysql+pymysql://root:password@127.0.0.1:3306/flask_mvc_db"
```

3. Opcionalmente configurar la clave secreta:

```powershell
$env:SECRET_KEY = "mi-clave-secreta"
```

## Crear entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecutar la aplicación

```powershell
python app.py
```

Luego abra `http://127.0.0.1:5000` en el navegador.

## Funcionalidades

- Listar productos
- Crear producto
- Editar producto
- Eliminar producto

## Estructura del proyecto

- `app.py`: punto de entrada
- `config.py`: configuración de Flask y MySQL
- `db.py`: inicializa SQLAlchemy
- `models/`: definiciones de tablas
- `repositories/`: acceso a datos
- `services/`: lógica de negocio
- `controllers/`: rutas y vistas
- `templates/`: vistas HTML
- `static/css/`: estilos minimalistas
