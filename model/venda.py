from datetime import datetime


class Venda:

    PEDIDO_REALIZADO = "Pedido realizado"
    PEDIDO_ENVIADO = "Pedido enviado"
    PEDIDO_ENTREGUE = "Pedido entregue"

    def __init__(
        self, id, idCliente, data, itens,
        idEntregador=None,
        situacao=PEDIDO_REALIZADO
    ):
        self.id = id
        self.idCliente = idCliente
        self.data = data
        self.itens = itens
        self.idEntregador = idEntregador
        self.situacao = situacao

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def idCliente(self):
        return self.__idCliente

    @idCliente.setter
    def idCliente(self, valor):
        self.__idCliente = valor

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, valor):
        try:
            data_venda = datetime.strptime(
                valor, "%d/%m/%Y %H:%M:%S"
            )
        except (ValueError, TypeError):
            raise ValueError("Data da venda inválida!")

        if data_venda > datetime.now():
            raise ValueError(
                "A data da venda não pode estar no futuro!"
            )

        self.__data = valor

    @property
    def itens(self):
        return self.__itens

    @itens.setter
    def itens(self, valor):
        self.__itens = valor

    @property
    def idEntregador(self):
        return self.__idEntregador

    @idEntregador.setter
    def idEntregador(self, valor):
        if valor is not None:
            if type(valor) is not int or valor <= 0:
                raise ValueError("ID do entregador inválido!")

        self.__idEntregador = valor

    @property
    def situacao(self):
        return self.__situacao

    @situacao.setter
    def situacao(self, valor):
        situacoes_validas = [
            Venda.PEDIDO_REALIZADO,
            Venda.PEDIDO_ENVIADO,
            Venda.PEDIDO_ENTREGUE
        ]

        if valor not in situacoes_validas:
            raise ValueError("Situação do pedido inválida!")

        if valor == Venda.PEDIDO_REALIZADO:
            if self.idEntregador is not None:
                raise ValueError(
                    "Pedido realizado não deve possuir entregador!"
                )

        elif self.idEntregador is None:
            raise ValueError(
                "O pedido precisa possuir um entregador!"
            )

        self.__situacao = valor

    @property
    def total(self):
        return round(
            sum(item.subtotal for item in self.__itens), 2
        )