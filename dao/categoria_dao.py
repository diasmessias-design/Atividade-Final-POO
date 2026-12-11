from dao.dao import DAO
from model.categoria import Categoria


class CategoriaDAO(DAO):
    arquivo = DAO.pasta_dados / "categorias.json"
    @classmethod
    def from_dict(cls, dados):
        return Categoria(
            dados["id"],
            dados["descricao"]
        )

    @classmethod
    def to_dict(cls, categoria):
        return {
            "id": categoria.id,
            "descricao": categoria.descricao
        }