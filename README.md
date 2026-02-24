# Django Tutorials — Tienda en línea

Proyecto Django de tienda en línea desarrollado como parte del tutorial de **EAFIT**. Aplicación web educativa que implementa páginas estáticas, CRUD de productos, comentarios por producto y comando para poblar datos de prueba.

---

## Descripción

Aplicación web de tienda en línea construida con Django que permite:

- **Páginas estáticas:** inicio, información (About) y contacto.
- **Productos:** listado, detalle y creación con validación de formularios.
- **Comentarios:** asociados a cada producto y mostrados en la vista de detalle.
- **Manejo de errores:** redirección a inicio ante IDs inválidos o inexistentes.
- **Datos de prueba:** comando `seed_products` para generar productos con Factory Boy.
- **Acceso externo:** habilitado para operar con **ngrok** (túnel HTTPS para exponer el servidor local).

---

## Tecnologías utilizadas

| Categoría        | Tecnología                          |
|------------------|-------------------------------------|
| **Framework**    | Django 6.0.2                        |
| **Lenguaje**     | Python 3.13+                        |
| **Base de datos**| SQLite3                             |
| **Frontend**     | Plantillas Django (DTL), Bootstrap 5.3 (CDN), CSS en `static/pages/app.css` |
| **Datos de prueba** | Factory Boy (comando `seed_products`) |

---

## Estructura del proyecto

```
tutorial1-Tópicos/
├── manage.py                    # CLI de Django (runserver, migrate, seed_products, etc.)
├── requirements.txt             # Dependencias Python
├── db.sqlite3                   # Base de datos (generada al migrar)
│
├── helloworld_project/          # Configuración del proyecto Django
│   ├── __init__.py
│   ├── settings.py              # Configuración principal (apps, BD, estáticos, etc.)
│   ├── urls.py                  # URLs raíz (admin + app pages)
│   ├── wsgi.py                  # Punto de entrada WSGI
│   └── asgi.py                  # Punto de entrada ASGI
│
└── pages/                       # Aplicación principal
    ├── __init__.py
    ├── admin.py                 # Registro en el panel de administración
    ├── apps.py                  # Configuración de la app (PagesConfig)
    ├── models.py                # Product, Comment
    ├── views.py                 # Vistas y ProductForm
    ├── urls.py                  # Rutas de la app (home, about, contact, products)
    ├── factories.py             # Factory Boy para Product (seed_products)
    ├── tests.py
    │
    ├── management/commands/
    │   └── seed_products.py     # Comando: python manage.py seed_products
    │
    ├── migrations/              # Migraciones de base de datos
    │   ├── 0001_initial.py      # Tabla Product
    │   └── 0002_comment.py      # Tabla Comment
    │
    ├── static/pages/
    │   └── app.css              # Estilos (Bootstrap + personalizados)
    │
    └── templates/
        ├── pages/
        │   ├── base.html        # Layout base y barra de navegación
        │   ├── home.html        # Página de inicio
        │   ├── about.html       # Información / About
        │   └── contact.html    # Contacto
        └── products/
            ├── index.html       # Lista de productos
            ├── show.html        # Detalle de producto y comentarios
            ├── create.html      # Formulario de creación
            └── success.html     # Confirmación tras crear producto
```

---

## Requisitos previos

- **Python 3.13+**
- **pip** (gestor de paquetes de Python)

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/[tu-usuario]/DjangoTutorials.git
cd DjangoTutorials
```

### 2. Crear y activar entorno virtual

**Windows (PowerShell o CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

Esto instala Django 6.0.2 y Factory Boy (para el comando `seed_products`).

### 4. Aplicar migraciones

```bash
python manage.py migrate
```

Se crea la base de datos SQLite (`db.sqlite3`) y las tablas `Product` y `Comment`.

### 5. (Opcional) Poblar productos de prueba

```bash
python manage.py seed_products
```

Genera 8 productos de ejemplo con nombres y precios aleatorios.

### 6. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

Abrir en el navegador: **http://127.0.0.1:8000/**

### 7. (Opcional) Exponer con ngrok

El proyecto está configurado para trabajar con **ngrok**. En `helloworld_project/settings.py`, `CSRF_TRUSTED_ORIGINS` incluye un origen ngrok de ejemplo. Para usar tu propio túnel:

1. Inicia el servidor: `python manage.py runserver`
2. En otra terminal, ejecuta ngrok: `ngrok http 8000`
3. Copia la URL HTTPS que ngrok te asigne (ej. `https://xxxx.ngrok-free.app`)
4. Añádela en `settings.py` dentro de `CSRF_TRUSTED_ORIGINS`:

```python
CSRF_TRUSTED_ORIGINS = [
    "https://tu-subdominio.ngrok-free.app",  # tu URL de ngrok
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]
```

Así podrás acceder a la aplicación desde internet y probar formularios y enlaces sin errores de CSRF.

---

## Ejemplos de uso

### Rutas disponibles

| URL | Descripción |
|-----|-------------|
| `/` | Página de inicio |
| `/about/` | Información (About) |
| `/contact/` | Página de contacto |
| `/products/` | Lista de productos |
| `/products/create` | Formulario para crear un producto |
| `/products/success` | Mensaje de éxito tras crear producto |
| `/products/<id>` | Detalle de un producto y sus comentarios |
| `/admin/` | Panel de administración de Django |

### Comandos útiles

```bash
# Crear superusuario para acceder a /admin/
python manage.py createsuperuser

# Ejecutar tests
python manage.py test

# Generar nuevas migraciones tras cambiar models.py
python manage.py makemigrations
python manage.py migrate
```

### Flujo típico

1. Iniciar el servidor con `python manage.py runserver`.
2. Navegar por **Home**, **About** y **Contact** desde la barra de navegación.
3. En **Products** ver el listado; hacer clic en un producto para ver detalle y comentarios.
4. En **Create Product** rellenar nombre y precio (validación: precio > 0); enviar y ver **Success**.
5. En la vista de detalle, los precios mayores a 2000 se muestran en rojo.

---

## Características implementadas

- Página de inicio, About y Contact
- Lista de productos con enlaces al detalle
- Detalle de producto con comentarios y precio condicional (rojo si > 2000)
- Creación de productos con validación (precio > 0, campos requeridos)
- Redirección a home si el ID del producto es inválido o no existe
- Barra de navegación responsive con Bootstrap 5
- Comando `seed_products` para datos de prueba con Factory Boy

---

## Autor

**Emmanuel Hernández**

---

## Licencia

Este proyecto está bajo la licencia **MIT**.
