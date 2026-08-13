from pathlib import Path

from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.biblioteca_servicio import BibliotecaServicio

OPCIONES_MENU = (
    ("1", "Registrar libro"),
    ("2", "Buscar libro"),
    ("3", "Actualizar libro"),
    ("4", "Eliminar libro"),
    ("5", "Listar libros"),
    ("6", "Registrar usuario"),
    ("7", "Buscar usuario"),
    ("8", "Actualizar usuario"),
    ("9", "Eliminar usuario"),
    ("10", "Listar usuarios"),
    ("11", "Prestar libro a usuario"),
    ("12", "Listar categorias unicas"),
    ("0", "Salir"),
)


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def mostrar_menu() -> None:
    print("\n===== BIBLIOTECA APP =====")
    for numero, descripcion in OPCIONES_MENU:
        print(f"{numero}. {descripcion}")


def guardar_libros(archivo_servicio: ArchivoServicio, biblioteca: BibliotecaServicio) -> None:
    guardado = archivo_servicio.guardar_libros(biblioteca.listar_libros())
    if not guardado:
        print("Los cambios no pudieron guardarse en el archivo.")


def registrar_libro(biblioteca: BibliotecaServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Registrar libro ---")
    codigo = pedir_texto("Codigo: ")
    titulo = pedir_texto("Titulo: ")
    autor = pedir_texto("Autor: ")
    categoria = pedir_texto("Categoria: ")

    try:
        libro = Libro(codigo, titulo, autor, categoria)
        registrado = biblioteca.registrar_libro(libro)

        if registrado:
            print("Libro registrado correctamente.")
            guardar_libros(archivo_servicio, biblioteca)
        else:
            print("El codigo ya se encuentra registrado.")
    except ValueError as error:
        print(error)


def buscar_libro(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Buscar libro ---")
    codigo = pedir_texto("Codigo del libro: ")
    libro = biblioteca.buscar_libro(codigo)

    if libro is None:
        print("Libro no encontrado.")
    else:
        print(libro)


def actualizar_libro(biblioteca: BibliotecaServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Actualizar libro ---")
    codigo = pedir_texto("Codigo del libro: ")

    if biblioteca.buscar_libro(codigo) is None:
        print("Libro no encontrado.")
        return

    nuevo_titulo = pedir_texto("Nuevo titulo: ")
    nuevo_autor = pedir_texto("Nuevo autor: ")
    nueva_categoria = pedir_texto("Nueva categoria: ")

    try:
        actualizado = biblioteca.actualizar_libro(
            codigo,
            nuevo_titulo,
            nuevo_autor,
            nueva_categoria,
        )

        if actualizado:
            print("Libro actualizado correctamente.")
            guardar_libros(archivo_servicio, biblioteca)
        else:
            print("Libro no encontrado.")
    except ValueError as error:
        print(error)


def eliminar_libro(biblioteca: BibliotecaServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Eliminar libro ---")
    codigo = pedir_texto("Codigo del libro: ")
    identificacion = biblioteca.obtener_identificacion_prestamo(codigo)

    if identificacion is not None:
        print(f"No se puede eliminar. El libro esta prestado al usuario {identificacion}.")
        return

    eliminado = biblioteca.eliminar_libro(codigo)

    if eliminado:
        print("Libro eliminado correctamente.")
        guardar_libros(archivo_servicio, biblioteca)
    else:
        print("Libro no encontrado.")


def listar_libros(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Lista de libros ---")
    libros = biblioteca.listar_libros()

    if len(libros) == 0:
        print("No hay libros registrados.")
        return

    for indice, libro in enumerate(libros):
        print(f"{indice + 1}. {libro}")

    primer_libro = libros[0]
    print(f"\nPrimer libro registrado: {primer_libro.titulo}")
    print(f"Total de libros: {biblioteca.contar_libros()}")


def registrar_usuario(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Registrar usuario ---")
    identificacion = pedir_texto("Identificacion: ")
    nombre = pedir_texto("Nombre: ")

    try:
        usuario = Usuario(identificacion, nombre)
        registrado = biblioteca.registrar_usuario(usuario)

        if registrado:
            print("Usuario registrado correctamente.")
        else:
            print("La identificacion ya se encuentra registrada.")
    except ValueError as error:
        print(error)


def buscar_usuario(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Buscar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")
    usuario = biblioteca.buscar_usuario(identificacion)

    if usuario is None:
        print("Usuario no encontrado.")
    else:
        print(usuario)


def actualizar_usuario(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Actualizar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")

    if biblioteca.buscar_usuario(identificacion) is None:
        print("Usuario no encontrado.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")

    try:
        actualizado = biblioteca.actualizar_usuario(identificacion, nuevo_nombre)

        if actualizado:
            print("Usuario actualizado correctamente.")
        else:
            print("Usuario no encontrado.")
    except ValueError as error:
        print(error)


def eliminar_usuario(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Eliminar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")
    eliminado = biblioteca.eliminar_usuario(identificacion)

    if eliminado:
        print("Usuario eliminado correctamente.")
    else:
        print("Usuario no encontrado o tiene libros prestados.")


def listar_usuarios(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Lista de usuarios ---")
    usuarios = biblioteca.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(f"{indice + 1}. {usuario}")


def prestar_libro_a_usuario(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Prestar libro a usuario ---")
    codigo_libro = pedir_texto("Codigo del libro: ")
    identificacion_usuario = pedir_texto("Identificacion del usuario: ")

    libro = biblioteca.buscar_libro(codigo_libro)
    if libro is None:
        print("Libro no encontrado.")
        return

    usuario = biblioteca.buscar_usuario(identificacion_usuario)
    if usuario is None:
        print("Usuario no encontrado.")
        return

    if not libro.disponible:
        print("El libro no esta disponible.")
        return

    prestado = biblioteca.prestar_libro(codigo_libro, identificacion_usuario)
    if prestado:
        print(f"Libro prestado correctamente a {usuario.nombre}.")
    else:
        print("No fue posible realizar el prestamo.")


def listar_categorias_unicas(biblioteca: BibliotecaServicio) -> None:
    print("\n--- Categorias unicas ---")
    categorias = biblioteca.obtener_categorias_unicas()

    if len(categorias) == 0:
        print("No hay categorias registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")

    categoria_consultada = pedir_texto("\nConsultar si existe una categoria (Enter para omitir): ")
    if categoria_consultada:
        if categoria_consultada in categorias:
            print("La categoria existe en la biblioteca.")
        else:
            print("La categoria no existe en la biblioteca.")


def ejecutar_menu() -> None:
    ruta_libros = Path(__file__).resolve().parent / "datos" / "libros.json"
    archivo_servicio = ArchivoServicio(str(ruta_libros))
    biblioteca = BibliotecaServicio(archivo_servicio.cargar_libros())

    opciones = {
        "1": lambda: registrar_libro(biblioteca, archivo_servicio),
        "2": lambda: buscar_libro(biblioteca),
        "3": lambda: actualizar_libro(biblioteca, archivo_servicio),
        "4": lambda: eliminar_libro(biblioteca, archivo_servicio),
        "5": lambda: listar_libros(biblioteca),
        "6": lambda: registrar_usuario(biblioteca),
        "7": lambda: buscar_usuario(biblioteca),
        "8": lambda: actualizar_usuario(biblioteca),
        "9": lambda: eliminar_usuario(biblioteca),
        "10": lambda: listar_usuarios(biblioteca),
        "11": lambda: prestar_libro_a_usuario(biblioteca),
        "12": lambda: listar_categorias_unicas(biblioteca),
    }

    print("Opciones disponibles:", ", ".join(opciones.keys()), "y 0 para salir.")

    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opcion: ")

        if opcion == "0":
            print("Gracias por usar Biblioteca App.")
            break

        accion = opciones.get(opcion)
        if accion is None:
            print("Opcion invalida.")
        else:
            accion()


if __name__ == "__main__":
    ejecutar_menu()
