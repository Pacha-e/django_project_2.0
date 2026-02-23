# Django Tutorials

Proyecto Django de tienda en línea desarrollado como parte del tutorial de EAFIT.

## Descripción

Aplicación web simple de tienda en línea construida con Django que permite:
- Ver lista de productos
- Ver detalles de un producto específico
- Crear nuevos productos
- Validación de formularios
- Manejo de errores de URL

## Requisitos

- Python 3.13+
- Django 6.0.2

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/[tu-usuario]/DjangoTutorials.git
cd DjangoTutorials
```

2. Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install django==6.0.2
```

4. Ejecutar migraciones:
```bash
python manage.py migrate
```

5. Iniciar el servidor:
```bash
python manage.py runserver
```

Acceder a http://127.0.0.1:8000/

## Estructura del Proyecto

```
helloworld_project/        # Configuración principal del proyecto
pages/                     # Aplicación principal
├── migrations/           # Migraciones de base de datos
├── static/              # Archivos estáticos (CSS, JS)
├── templates/           # Plantillas HTML
│   └── pages/
│       ├── base.html         # Template base
│       ├── home.html         # Página de inicio
│       ├── about.html        # Página de información
│       ├── contact.html      # Página de contacto
│       └── products/
│           ├── index.html    # Lista de productos
│           ├── show.html     # Detalle del producto
│           ├── create.html   # Formulario de creación
│           └── success.html  # Página de éxito
├── views.py             # Vistas de la aplicación
├── urls.py              # Rutas de la aplicación
├── models.py            # Modelos (no usado en este tutorial)
└── forms.py             # Formularios

manage.py                # Script de gestión de Django
db.sqlite3               # Base de datos SQLite
```

## Características Implementadas

- ✅ Página de inicio
- ✅ Página de información (About)
- ✅ Página de contacto
- ✅ Lista de productos
- ✅ Detalle de producto con redirección de errores
- ✅ Creación de productos con validación
- ✅ Precios con condicionales en template
- ✅ Validación de formularios
- ✅ Barra de navegación responsive con Bootstrap

## Actividades Completadas

- Activity 2: Agregar ruta "/products" en navbar
- Activity 3: Agregar precios y mostrarlos en detalles
- Activity 4: Redirección a home si producto inválido
- Activity 5: Mostrar nombre en rojo si precio > 100
- Activity 6: Validación de formularios vacíos
- Activity 7: Validación de precios > 0
- Activity 8: Mensaje de éxito al crear producto
- Activity 9: Link a crear producto en navbar

## Autor

Emmanuel Hernández

## Licencia

MIT
