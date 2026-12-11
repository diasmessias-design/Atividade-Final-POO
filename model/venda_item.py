import math

class VendaItem:
    def __init__(self, idProduto, descricao, quantidade, preco):
        self.idProduto = idProduto
        self.descricao = descricao
        self.quantidade = quantidade
        self.preco = preco

    @property
    def idProduto(self):
        return self.__idProduto

    @idProduto.setter
    def idProduto(self, valor):
        self.__idProduto = valor

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        if not valor.strip():
            raise ValueError("A descrição do item não pode ser vazia!")
        self.__descricao = valor.strip()

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, valor):

        if type(valor) is not int:
            raise ValueError(
                "A quantidade do item deve ser um número inteiro!"
            )

        if valor <= 0:
            raise ValueError(
                "A quantidade do item deve ser maior que zero!"
            )

        self.__quantidade = valor

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):

        if type(valor) not in (int, float):
            raise ValueError(
                "O preço do item deve ser numérico!"
            )

        if not math.isfinite(valor):
            raise ValueError(
                "O preço do item deve ser um valor finito!"
            )

        if valor < 0:
            raise ValueError(
                "O preço do item não pode ser negativo!"
            )

        self.__preco = valor

    @property
    def subtotal(self):
        return round(self.__quantidade * self.__preco, 2)