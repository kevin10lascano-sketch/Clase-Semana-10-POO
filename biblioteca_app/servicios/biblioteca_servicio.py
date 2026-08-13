from modelos.libro import Libro
from modelos.usuario import Usuario


class BibliotecaServicio:
    def __init__(self, libros_iniciales: list[Libro] | None = None) -> None:
        self._libros: list[Libro] = libros_iniciales.copy() if libros_iniciales else []
        self._usuarios: list[Usuario] = []
        self._prestamos: dict[str, str] = {}

    def cargar_libros(self, libros: list[Libro]) -> None:
        self._libros = libros.copy()
        self._prestamos.clear()

    def registrar_libro(self, libro: Libro) -> bool:
        if self.buscar_libro(libro.codigo) is not None:
            return False

        self._libros.append(libro)
        return True

    def buscar_libro(self, codigo: str) -> Libro | None:
        codigo = codigo.strip()
        for libro in self._libros:
            if libro.codigo == codigo:
                return libro
        return None

    def actualizar_libro(
        self,
        codigo: str,
        nuevo_titulo: str,
        nuevo_autor: str,
        nueva_categoria: str,
    ) -> bool:
        libro = self.buscar_libro(codigo)
        if libro is None:
            return False

        libro.titulo = nuevo_titulo
        libro.autor = nuevo_autor
        libro.categoria = nueva_categoria
        return True

    def eliminar_libro(self, codigo: str) -> bool:
        libro = self.buscar_libro(codigo)
        if libro is None:
            return False
        if codigo.strip() in self._prestamos:
            return False

        self._libros.remove(libro)
        return True

    def listar_libros(self) -> list[Libro]:
        return self._libros.copy()

    def contar_libros(self) -> int:
        return len(self._libros)

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def actualizar_usuario(self, identificacion: str, nuevo_nombre: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        if identificacion.strip() in self._prestamos.values():
            return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    def prestar_libro(self, codigo_libro: str, identificacion_usuario: str) -> bool:
        libro = self.buscar_libro(codigo_libro)
        usuario = self.buscar_usuario(identificacion_usuario)

        if libro is None or usuario is None:
            return False
        if not libro.disponible:
            return False

        libro.prestar()
        self._prestamos[libro.codigo] = usuario.identificacion
        return True

    def obtener_identificacion_prestamo(self, codigo_libro: str) -> str | None:
        return self._prestamos.get(codigo_libro.strip())

    def obtener_categorias_unicas(self) -> set[str]:
        categorias: set[str] = set()
        for libro in self._libros:
            categorias.add(libro.categoria)
        return categorias

    def existe_categoria(self, categoria: str) -> bool:
        return categoria.strip() in self.obtener_categorias_unicas()
