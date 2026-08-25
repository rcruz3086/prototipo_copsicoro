# Prototipo COPSICORO

## Descripción

Prototipo de un sistema web para el Colegio de Psicólogos de El Oro (COPSICORO), desarrollado como parte del proyecto de vinculación.

El prototipo permite representar la estructura y navegación de diferentes secciones informativas de la institución, así como una interfaz de inicio de sesión conectada a una base de datos PostgreSQL.

## Tecnologías utilizadas

* **Python**
* **Flask**
* **HTML5**
* **CSS3**
* **PostgreSQL**
* **psycopg2**
* **python-dotenv**

## Estructura del proyecto

```text
prototipo_copsicoro/
│
├── static/
│   ├── css/
│   │   ├── capacitaciones.css
│   │   ├── inicio.css
│   │   ├── noticias_eventos.css
│   │   ├── style.css
│   │   └── styleoriginal.css
│   │
│   └── img/
│       ├── noticias/
│       │   ├── noticia-1.jpg
│       │   ├── noticia-2.jpg
│       │   └── noticia-3.jpg
│       │
│       ├── capacitacion-1.jpg
│       ├── capacitacion-2.jpg
│       ├── capacitacion-3.jpg
│       ├── capacitacion-4.jpg
│       ├── capacitacion-5.jpg
│       ├── capacitacion-6.jpg
│       ├── logo-copsicoro.png
│       └── slider-1.jpg
│
├── templates/
│   ├── capacitaciones.html
│   ├── inicio.html
│   ├── login.html
│   ├── navbar.html
│   ├── nosotros.html
│   ├── noticias_eventos.html
│   ├── psicologia_clinica.html
│   └── psicologia_educativa.html
│
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## Secciones del prototipo

El prototipo cuenta con diferentes páginas y secciones, entre ellas:

* Inicio
* Nosotros
* Noticias y eventos
* Capacitaciones
* Psicología clínica
* Psicología educativa
* Inicio de sesión

## Base de datos

El prototipo utiliza **PostgreSQL** para realizar la conexión y consulta de información relacionada con los usuarios y socios.

Las credenciales de conexión se almacenan mediante variables de entorno en un archivo `.env`. Este archivo no se incluye en el repositorio público por motivos de seguridad.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/rcruz3086/prototipo_copsicoro.git
```

### 2. Ingresar a la carpeta

```bash
cd prototipo_copsicoro
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual en Windows

```bash
venv\Scripts\activate
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Configurar las variables de entorno

Crear un archivo `.env` en la carpeta principal del proyecto con las credenciales correspondientes de PostgreSQL.

Ejemplo:

```text
DB_HOST=localhost
DB_NAME=copsicoro
DB_USER=postgres
DB_PASSWORD=TU_CONTRASEÑA
DB_PORT=5432
```

### 7. Ejecutar el proyecto

```bash
python app.py
```

Luego abrir en el navegador:

```text
http://127.0.0.1:5000
```

## Seguridad

El archivo `.env` y el entorno virtual `venv` se encuentran excluidos mediante `.gitignore`, por lo que las credenciales de la base de datos y los archivos propios del entorno virtual no se publican en el repositorio.

## Proyecto de vinculación

**Colegio de Psicólogos de El Oro (COPSICORO)**

**Carrera:** Desarrollo de Aplicaciones Web
