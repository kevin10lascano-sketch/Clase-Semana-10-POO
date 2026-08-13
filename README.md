# Biblioteca App

Proyecto academico en Python para practicar Programacion Orientada a Objetos, estructuras de datos, manejo de archivos JSON y manejo de excepciones.

La aplicacion administra libros y usuarios desde consola. Los libros se conservan en un archivo JSON para que sigan disponibles al cerrar y volver a ejecutar el programa.

## Estructura del proyecto

```text
biblioteca_app/
|
|-- datos/
|   `-- libros.json
|
|-- modelos/
|   |-- __init__.py
|   |-- libro.py
|   `-- usuario.py
|
|-- servicios/
|   |-- __init__.py
|   |-- archivo_servicio.py
|   `-- biblioteca_servicio.py
|
|-- main.py
`-- README.md
```

La carpeta `datos/` no representa una nueva capa de la arquitectura. Solo es la ubicacion fisica donde la aplicacion guarda el archivo `libros.json`.

## Ejecucion

Desde la carpeta `biblioteca_app`, ejecutar:

```bash
python main.py
```

## Responsabilidades

- `modelos/libro.py`: contiene la clase `Libro`, sus validaciones y la conversion simple a diccionario.
- `modelos/usuario.py`: contiene la clase `Usuario` y sus validaciones principales.
- `servicios/biblioteca_servicio.py`: administra las colecciones de libros, usuarios y prestamos durante la ejecucion.
- `servicios/archivo_servicio.py`: lee y escribe los libros en formato JSON usando `with open(...)`, `json.load()` y `json.dump()`.
- `main.py`: contiene el menu de consola, crea los servicios, carga los datos iniciales y solicita el guardado cuando cambian los libros.

## Persistencia con JSON

Al iniciar la aplicacion, `main.py` crea un `ArchivoServicio` y solicita la carga de `datos/libros.json`. Los diccionarios obtenidos desde el archivo se convierten nuevamente en objetos `Libro`, por lo que el resto del sistema sigue trabajando con objetos y no con diccionarios.

Cuando se registra, actualiza o elimina un libro, la lista actual de objetos se convierte a una lista de diccionarios y se guarda nuevamente en `libros.json`.

Flujo principal:

```text
Inicio de la aplicacion
        |
Leer datos/libros.json
        |
Convertir diccionarios a objetos Libro
        |
Cargar objetos en BibliotecaServicio
        |
Ejecutar el menu de consola
```

Flujo de guardado:

```text
Operacion sobre libros
        |
BibliotecaServicio modifica la lista en memoria
        |
Libro se convierte a diccionario
        |
ArchivoServicio actualiza datos/libros.json
```

## Manejo de excepciones

El proyecto mantiene `ValueError` para validaciones propias de los modelos, como campos vacios.

En `ArchivoServicio` se manejan excepciones especificas relacionadas con archivos:

- `FileNotFoundError`: permite iniciar con una lista vacia cuando `libros.json` todavia no existe.
- `json.JSONDecodeError`: informa cuando el archivo existe pero no contiene JSON valido.
- `PermissionError`: informa cuando no existen permisos suficientes para leer o escribir el archivo.

No se utilizan librerias externas ni bases de datos. El objetivo de esta semana es observar una persistencia basica y comprensible usando archivos JSON.

## Uso justificado de las estructuras de datos

El proyecto utiliza `list`, `tuple`, `dict` y `set` en lugares donde cada estructura cumple una responsabilidad concreta dentro del sistema. No se reemplazan las clases `Libro` y `Usuario` por diccionarios, porque esas entidades siguen siendo objetos con atributos, propiedades y validaciones.

### list: colecciones de libros y usuarios

Se utiliza en `servicios/biblioteca_servicio.py` para guardar libros y usuarios mientras el programa esta en ejecucion:

```python
self._libros: list[Libro] = []
self._usuarios: list[Usuario] = []
```

La lista permite registrar, recorrer, buscar, actualizar, listar y eliminar objetos.

### tuple: opciones fijas del menu

Se utiliza en `main.py` para definir las opciones principales del menu. Es apropiada porque esas opciones no necesitan modificarse durante la ejecucion.

### dict: relacion entre claves y valores

Se utiliza en `main.py` para relacionar opciones del menu con funciones, y en `BibliotecaServicio` para registrar temporalmente los prestamos durante la ejecucion.

### set: categorias sin duplicados

Se utiliza en `obtener_categorias_unicas()` para mostrar cada categoria una sola vez.

## Menu principal

El programa permite:

1. Registrar libro
2. Buscar libro
3. Actualizar libro
4. Eliminar libro
5. Listar libros
6. Registrar usuario
7. Buscar usuario
8. Actualizar usuario
9. Eliminar usuario
10. Listar usuarios
11. Prestar libro a usuario
12. Listar categorias unicas
0. Salir
