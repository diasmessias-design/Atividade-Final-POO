from dao.dao import DAO
from model.cliente import Cliente


class ClienteDAO(DAO):
    arquivo = DAO.pasta_dados / "clientes.json"

    @classmethod
    def from_dict(cls, dados):
        return Cliente(
            dados["id"],
            dados["nome"],
            dados["email"],
            dados["fone"],
            dados.get("senha", "")
        )

    @classmethod
    def to_dict(cls, cliente):
        return {
            "id": cliente.id,
            "nome": cliente.nome,
            "email": cliente.email,
            "fone": cliente.fone,
            "senha": cliente.senha
        }