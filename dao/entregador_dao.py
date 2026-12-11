from dao.dao import DAO
from model.entregador import Entregador


class EntregadorDAO(DAO):
    arquivo = DAO.pasta_dados / "entregadores.json"

    @classmethod
    def from_dict(cls, dados):
        return Entregador(
            dados["id"],
            dados["nome"],
            dados["email"],
            dados["fone"],
            dados["senha"]
        )

    @classmethod
    def to_dict(cls, entregador):
        return {
            "id": entregador.id,
            "nome": entregador.nome,
            "email": entregador.email,
            "fone": entregador.fone,
            "senha": entregador.senha
        }