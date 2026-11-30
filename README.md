proyecto academico de configuracion de un entorno de desarrollo basado en contenedores Docker mediante WSL2 y Ubuntu.

# Entorno de desarrollo basado en contenedores Docker

Proyecto académico de configuración e implementación de un entorno de desarrollo basado en contenedores Docker, utilizando WSL2 y Ubuntu.

## 1. Descripción del proyecto

Este proyecto consiste en la construcción de un entorno de desarrollo controlado mediante contenedores Docker, utilizando WSL2 y Ubuntu desde Windows.

El entorno integra diferentes servicios que permiten desarrollar, ejecutar, administrar y monitorear aplicaciones dentro de una infraestructura organizada mediante Docker Compose.

La solución está compuesta por seis servicios conectados a través de una red interna de Docker, facilitando la comunicación entre las aplicaciones y la base de datos.

## 2. Objetivos

- Configurar un entorno de desarrollo utilizando Docker y Docker Compose.
- Implementar servicios independientes mediante contenedores.
- Establecer comunicación entre los diferentes servicios.
- Administrar una base de datos PostgreSQL mediante pgAdmin 4.
- Disponer de un entorno de desarrollo interactivo con JupyterLab.
- Implementar una aplicación web para monitorear recursos del sistema.
- Verificar el funcionamiento de los servicios desde el navegador y la terminal.

## 3. Integrantes

- Andry Julieth Enriquez Rodriguez.
- Karen Dayana Sepúlveda Rendon.

## 4. Tecnologías y herramientas

- Docker.
- Docker Compose.
- Docker Desktop.
- WSL2.
- Ubuntu.
- Nginx.
- Node.js.
- Express.
- PostgreSQL.
- pgAdmin 4.
- JupyterLab.
- Python.
- Flask.
- psutil.
- Git y GitHub.

## 5. Servicios del entorno

El proyecto está compuesto por los siguientes seis servicios:

| Servicio | Función | Puerto |
|---|---|---|
| Nginx | Servidor web y proxy inverso hacia Node.js. | 8080 |
| Node.js | Servidor de aplicaciones desarrollado con Express. | 3000 |
| PostgreSQL | Sistema de gestión de bases de datos. | 5432 (interno) |
| pgAdmin 4 | Interfaz web para administrar PostgreSQL. | 5050 |
| JupyterLab | Entorno interactivo para ejecutar código y trabajar con notebooks. | 8888 |
| Monitoreo | Aplicación web desarrollada con Flask para consultar recursos del sistema. | 5000 |

Todos los servicios están conectados mediante una red personalizada de Docker llamada `red_proyecto`.

## 6. Aplicación de monitoreo

Se implementó una aplicación web utilizando Python, Flask y la biblioteca psutil.

Esta aplicación permite consultar información sobre:

- Porcentaje de uso de CPU.
- Memoria RAM total, utilizada y porcentaje de uso.
- Almacenamiento total, utilizado y porcentaje de uso.
- Información del sistema operativo y nombre del equipo.

La aplicación cuenta con un panel web que actualiza la información automáticamente y una API que entrega los datos en formato JSON.

**Direcciones de acceso:**

- Panel de monitoreo: http://localhost:5000
- API de monitoreo: http://localhost:5000/api/estado

## 7. Estructura del proyecto

La organización de carpetas y archivos es la siguiente:

```text
entorno-desarrollo-contenedores/
│
├── .env
├── .gitignore
├── README.md
├── docker-compose.yml
│
├── evidencias/
│
├── monitoreo/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── jupyter/
│   └── Dockerfile
│
├── nginx/
│   ├── Dockerfile
│   └── default.conf
│
├── node/
│   ├── Dockerfile
│   ├── package.json
│   └── server.js
│
├── postgres/
│   └── init.sql
│
└── pgadmin/
```

## 8. Requisitos previos

Para ejecutar el proyecto se requiere:

- Windows con WSL2 habilitado.
- Ubuntu instalado en WSL2.
- Docker Desktop instalado y conectado a WSL2.
- Docker Compose disponible desde la terminal de Ubuntu.
- Git instalado.

## 9. Configuración del proyecto

Antes de iniciar los contenedores, se debe verificar que el archivo `.env` esté configurado con las variables de entorno necesarias para PostgreSQL y pgAdmin, de acuerdo con la configuración del archivo `docker-compose.yml`.

Este archivo contiene información de configuración y credenciales, por lo que no debe publicarse en GitHub.

El archivo `.gitignore` debe excluir `.env` para evitar subir información privada al repositorio.

## 10. Instalación y ejecución

### 10.1. Ubicarse en la carpeta del proyecto

```bash
cd ~/entorno-desarrollo-contenedores
```

### 10.2. Construir las imágenes

```bash
docker compose build
```

### 10.3. Iniciar los servicios

```bash
docker compose up -d
```

### 10.4. Verificar el estado de los contenedores

```bash
docker compose ps
```

Este comando permite comprobar que los seis servicios se encuentren en ejecución.

### 10.5. Consultar los registros de un servicio

```bash
docker logs aplicacion_monitoreo
```

También se pueden consultar los registros de los demás contenedores utilizando sus respectivos nombres.

## 11. Acceso a las interfaces

Una vez iniciados los contenedores, se puede acceder a los servicios desde el navegador:

| Servicio | Dirección |
|---|---|
| Nginx | http://localhost:8080 |
| Node.js | http://localhost:3000 |
| pgAdmin 4 | http://localhost:5050 |
| JupyterLab | http://localhost:8888 |
| Monitoreo | http://localhost:5000 |
| API de monitoreo | http://localhost:5000/api/estado |

PostgreSQL funciona internamente en el puerto 5432 y se administra mediante pgAdmin 4.

## 12. Pruebas y verificaciones

Durante el desarrollo se realizaron las siguientes comprobaciones:

- Construcción de las imágenes Docker de los servicios correspondientes.
- Inicio de los seis contenedores mediante Docker Compose.
- Verificación del estado de los contenedores.
- Comprobación de la red personalizada y de la conexión de los servicios.
- Prueba del servidor Nginx y su comunicación con Node.js.
- Verificación de la conexión entre Node.js y PostgreSQL.
- Acceso y administración de la base de datos mediante pgAdmin 4.
- Ejecución de código en JupyterLab.
- Verificación del panel web de monitoreo.
- Consulta de la API de monitoreo y revisión de los registros del contenedor.

Las pruebas realizadas permitieron comprobar el funcionamiento de los servicios y su integración dentro del entorno Docker.

## 13. Detener los servicios

Para detener los contenedores se utiliza:

```bash
docker compose stop
```

Para detener y eliminar los contenedores y la red creada por Compose:

```bash
docker compose down
```

**Nota:** Los datos persistentes pueden mantenerse en los volúmenes de Docker. No utilizar `docker compose down -v` si se desea conservarlos.

## 14. Estado del proyecto

**Proyecto implementado y probado.**

Se configuraron los seis servicios, se estableció la comunicación entre ellos y se verificaron sus interfaces y funcionalidades principales.

## 15. Autoras

Proyecto académico realizado por Andry Julieth Enriquez Rodriguez y Karen Dayana Sepúlveda Rendon, estudiantes de Ingeniería de Sistemas de la Universidad del Valle, Sede Tuluá.
