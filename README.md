# 🛠️ Oficio y Origen - Gestión de Artesanía

Este proyecto es una aplicación web desarrollada con **Flask** que permite gestionar un inventario de productos artesanos conectado a una base de datos **MariaDB**.

## 🚀 Características
- **Buscador:** Filtrado de productos por nombre y precio máximo.
- **Edición:** Posibilidad de modificar nombre, precio y stock de los productos.
- **Arquitectura:** Servidor Web (Debian) y Servidor DB (Debian) separados.
- **Acceso Externo:** Túnel mediante **Ngrok**.

## 🛠️ Instalación
1. Clonar el repo.
2. Instalar dependencias: `pip install -r requirements.txt`
3. Configurar la IP de la base de datos en `app.py`.
4. Ejecutar: `python3 app.py`
