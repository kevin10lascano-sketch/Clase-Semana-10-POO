class Libro:
    def __init__(self, codigo: str, titulo: str, autor: str, categoria: str) -> None:
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self._disponible = True

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El codigo no puede estar vacio.")
        self._codigo = valor.strip()

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El campo titulo no puede estar vacio.")
        self._titulo = valor.strip()

    @property
    def autor(self) -> str:
        return self._autor

    @autor.setter
    def autor(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El autor no puede estar vacio.")
        self._autor = valor.strip()

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La categoria no puede estar vacia.")
        self._categoria = valor.strip()

    @property
    def disponible(self) -> bool:
        return self._disponible

    @property
    def estado(self) -> str:
        if self._disponible:
            return "Disponible"
        return "Prestado"

    def prestar(self) -> bool:
        if not self._disponible:
            return False
        self._disponible = False
        return True

    def devolver(self) -> bool:
        if self._disponible:
            return False
        self._disponible = True
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "codigo": self.codigo,
            "titulo": self.titulo,
            "autor": self.autor,
            "categoria": self.categoria,
        }

    def __str__(self) -> str:
        return (
            f"Codigo: {self.codigo} | Titulo: {self.titulo} | "
            f"Autor: {self.autor} | Categoria: {self.categoria} | Estado: {self.estado}"
        )
