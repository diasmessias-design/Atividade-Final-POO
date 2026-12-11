class Categoria:
    def __init__(self, id, descricao):
        self.id = id
        self.descricao = descricao

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        if not valor.strip():
            raise ValueError("A descrição da categoria não pode ser vazia!")
        self.__descricao = valor.strip()