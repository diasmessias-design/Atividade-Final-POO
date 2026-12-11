import math

class Produto:
    def __init__(self, id, descricao, preco, estoque,
                 idCategoria, imagem=""):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.idCategoria = idCategoria
        self.imagem = imagem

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
            raise ValueError(
                "A descrição do produto não pode ser vazia!"
            )
        self.__descricao = valor.strip()

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):

        if type(valor) not in (int, float):
            raise ValueError(
                "O preço do produto deve ser numérico!"
            )

        if not math.isfinite(valor):
            raise ValueError(
                "O preço do produto deve ser um valor finito!"
            )

        if valor < 0:
            raise ValueError(
                "O preço do produto não pode ser negativo!"
            )

        self.__preco = valor

    @property
    def estoque(self):
        return self.__estoque

    @estoque.setter
    def estoque(self, valor):

        if type(valor) is not int:
            raise ValueError(
                "O estoque do produto deve ser um número inteiro!"
            )

        if valor < 0:
            raise ValueError(
                "O estoque do produto não pode ser negativo!"
            )

        self.__estoque = valor

    @property
    def idCategoria(self):
        return self.__idCategoria

    @idCategoria.setter
    def idCategoria(self, valor):
        self.__idCategoria = valor

    @property
    def imagem(self):
        return self.__imagem

    @imagem.setter
    def imagem(self, valor):
        if not isinstance(valor, str):
            raise ValueError(
                "O caminho da imagem deve ser um texto!"
            )
        self.__imagem = valor.strip()