from dao.dao import DAO
from model.produto import Produto


class ProdutoDAO(DAO):
    arquivo = DAO.pasta_dados / "produtos.json"

    @classmethod
    def from_dict(cls, dados):
        return Produto(
            dados["id"],
            dados["descricao"],
            dados["preco"],
            dados["estoque"],
            dados["idCategoria"],
            dados.get("imagem", "")
        )

    @classmethod
    def to_dict(cls, produto):
        return {
            "id": produto.id,
            "descricao": produto.descricao,
            "preco": produto.preco,
            "estoque": produto.estoque,
            "idCategoria": produto.idCategoria,
            "imagem": produto.imagem
        }