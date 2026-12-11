from dao.dao import DAO
from model.venda import Venda
from model.venda_item import VendaItem


class VendaDAO(DAO):
    arquivo = DAO.pasta_dados / "vendas.json"

    @classmethod
    def from_dict(cls, dados):
        itens = [
            VendaItem(
                i["idProduto"],
                i["descricao"],
                i["quantidade"],
                i["preco"]
            )
            for i in dados["itens"]
        ]

        return Venda(
            dados["id"],
            dados["idCliente"],
            dados["data"],
            itens,
            dados.get("idEntregador", None),
            dados.get(
                "situacao",
                Venda.PEDIDO_REALIZADO
            )
        )

    @classmethod
    def to_dict(cls, venda):
        return {
            "id": venda.id,
            "idCliente": venda.idCliente,
            "data": venda.data,
            "idEntregador": venda.idEntregador,
            "situacao": venda.situacao,
            "total": venda.total,
            "itens": [
                {
                    "idProduto": item.idProduto,
                    "descricao": item.descricao,
                    "quantidade": item.quantidade,
                    "preco": item.preco,
                    "subtotal": item.subtotal
                }
                for item in venda.itens
            ]
        }