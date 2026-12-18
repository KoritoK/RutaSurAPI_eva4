# RutaSur Fleet & Service API

API RESTful para el taller RutaSur Fleet & Service, hecha con Django, Django REST Framework y MySQL. Administra clientes, categorías de servicio, vehículos y órdenes de trabajo. Recibe y responde en JSON.

- **Estudiante:** Maximo Correa Diaz
- **Sección:** TI3041
- **Asignatura:** Programación Back End, INACAP Talca
- **Docente:** Cristofher Rojas
- **Video demostrativo:** `RutaSur_video.mp4`, entregado junto al proyecto

Por indicación del docente, esta versión no usa JWT.

## Requisitos

- Python 3.10 o superior
- MySQL 8 (se puede administrar con MySQL Workbench)
- Postman para las pruebas

## Instalación

### Opción 1: con iniciar.bat

1. Encender MySQL.
2. Abrir `iniciar.bat` con doble clic.
3. La primera vez se abre el archivo `.env`. Hay que escribir el usuario y la clave de MySQL en `DB_USER` y `DB_PASSWORD`, guardar y cerrar.

El archivo instala las dependencias, crea la base con sus datos de prueba y abre la API en el navegador.

### Opción 2: paso a paso

1. En MySQL Workbench, abrir `rutasur_db.sql` y ejecutarlo. Crea la base `rutasur_db` con sus tablas y datos. Si la base ya existe, reemplaza sus tablas.
2. En la carpeta del proyecto, crear el archivo `.env`:

```bat
copy .env.example .env
```

3. Completar el `.env` con los datos propios:

```env
SECRET_KEY=una-clave-secreta
DB_NAME=rutasur_db
DB_USER=tu_usuario_mysql
DB_PASSWORD=tu_password_mysql
DB_HOST=localhost
DB_PORT=3306
```

4. Instalar las dependencias y levantar el servidor:

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

La API queda en `http://127.0.0.1:8000/api/clientes/`.

Para crear la base sin importar el `.sql`, se crea una base vacía llamada `rutasur_db` y, después de `migrate`, se cargan los datos con `python manage.py loaddata datos_iniciales`.

## Estructura

```
rutaSurAPI/
├── manage.py
├── iniciar.bat
├── requirements.txt
├── .env.example
├── rutasur_db.sql          Respaldo de la base de datos
├── README.md
├── desarrollo_IA.md        Registro del uso de IA
├── pruebas/                Colección de Postman
├── rutaSurAPI/             Proyecto: settings.py y urls.py
└── taller/                 App: modelos, serializers, vistas, migraciones y datos iniciales
```

Las vistas usan `GenericAPIView` con los mixins de DRF. Cada recurso tiene una clase para la lista (GET, POST) y otra para el detalle (GET, PUT, PATCH, DELETE).

## Modelos

| Modelo | Campos | Relaciones |
|---|---|---|
| Cliente | rut (único), nombre, correo (único), telefono | |
| CategoriaServicio | nombre (único), descripcion, activa | |
| Vehiculo | patente (única), marca, modelo, anio, propietario | propietario: Cliente (CASCADE) |
| OrdenTrabajo | folio (único), vehiculo, categoria, diagnostico, costo_total, estado, fecha_creacion | vehiculo: Vehiculo (PROTECT), categoria: CategoriaServicio (PROTECT) |

Estados de una orden: `INGRESADA`, `EN_REPARACION` y `FINALIZADA`.

## Endpoints

| Recurso | Lista (GET, POST) | Detalle (GET, PUT, PATCH, DELETE) |
|---|---|---|
| Clientes | `/api/clientes/` | `/api/clientes/<id>/` |
| Categorías | `/api/categorias/` | `/api/categorias/<id>/` |
| Vehículos | `/api/vehiculos/` | `/api/vehiculos/<id>/` |
| Órdenes | `/api/ordenes/` | `/api/ordenes/<id>/` |

Filtros opcionales: `/api/categorias/?activa=true` y `/api/ordenes/?estado=FINALIZADA`.

| Código | Cuándo se devuelve |
|---|---|
| 200 | Consulta o actualización correcta |
| 201 | Registro creado |
| 204 | Registro eliminado |
| 400 | Datos inválidos, o se intenta eliminar algo que tiene órdenes asociadas |
| 404 | El id no existe |

## Ejemplos de JSON

**POST /api/clientes/**

```json
{
  "rut": "11.111.111-1",
  "nombre": "Cliente de Prueba",
  "correo": "prueba@rutasur.cl",
  "telefono": "+56911112222"
}
```

El RUT se guarda como `11111111-1`.

**POST /api/categorias/**

```json
{
  "nombre": "Alineación y Balanceo",
  "descripcion": "Alineación computarizada y balanceo de ruedas.",
  "activa": true
}
```

**POST /api/vehiculos/**

```json
{
  "patente": "zx-cv-90",
  "marca": "Kia",
  "modelo": "Rio",
  "anio": 2020,
  "propietario": 1
}
```

La patente se guarda como `ZXCV90`. La respuesta agrega `propietario_nombre` y `propietario_rut`.

**POST /api/ordenes/**

```json
{
  "folio": "RS-9001",
  "vehiculo": 1,
  "categoria": 2,
  "diagnostico": "Ruido en la suspensión delantera.",
  "costo_total": 55000,
  "estado": "INGRESADA"
}
```

La respuesta agrega `vehiculo_patente`, `cliente_nombre` y `categoria_nombre`.

**PATCH /api/ordenes/1/**

```json
{
  "categoria": 3
}
```

La categoría 3 está inactiva, así que responde 400:

```json
{
  "categoria": ["La categoría \"Carga de Aire Acondicionado\" está inactiva y no puede usarse en una orden."]
}
```

## Validaciones

- **RUT:** sin espacios, con guion y dígito verificador. Se quitan los puntos y la K queda en mayúscula.
- **Correo:** único. Se guarda en minúsculas.
- **Año del vehículo:** entre 1960 y 2027.
- **Patente:** mínimo 6 caracteres alfanuméricos. Se guarda en mayúsculas, sin guiones ni espacios.
- **Costo total:** mayor a 0.
- **Categoría inactiva:** no se puede crear ni actualizar una orden con ella.
- **Orden FINALIZADA:** el diagnóstico debe tener al menos 15 caracteres.

## Datos precargados

3 clientes, 3 categorías (2 activas y 1 inactiva), 4 vehículos y 6 órdenes de trabajo (2 en cada estado).

## Pruebas

Importar `pruebas/RutaSur_API.postman_collection.json` en Postman, con el servidor encendido. La versión gratis de Thunder Client no sirve para esta colección, porque no ejecuta los scripts de verificación. Tiene 49 peticiones: CRUD de las 4 tablas, errores 400 por cada regla y errores 404. Conviene ejecutarlas en orden y con los datos originales.

## Uso de IA

Se usó IA como apoyo en el desarrollo. El detalle está en [desarrollo_IA.md](desarrollo_IA.md).
