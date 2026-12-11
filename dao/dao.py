import json
from pathlib import Path


class DAO:
    pasta_dados = Path(__file__).resolve().parent.parent / "data"
    arquivo = ""

    @classmethod
    def listar(cls):
        try:
            with open(cls.arquivo, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            return [cls.from_dict(d) for d in dados]

        except FileNotFoundError:
            return []

    @classmethod
    def salvar(cls, objetos):
        dados = [cls.to_dict(objeto) for objeto in objetos]

        with open(cls.arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    @classmethod
    def inserir(cls, objeto):
        objetos = cls.listar()

        objeto.id = max(
            (o.id for o in objetos), default=0
        ) + 1

        objetos.append(objeto)
        cls.salvar(objetos)

    @classmethod
    def listar_id(cls, id):
        for objeto in cls.listar():
            if objeto.id == id:
                return objeto

        return None

    @classmethod
    def atualizar(cls, objeto):
        objetos = cls.listar()

        for i, o in enumerate(objetos):
            if o.id == objeto.id:
                objetos[i] = objeto
                cls.salvar(objetos)
                return

    @classmethod
    def excluir(cls, id):
        objetos = cls.listar()

        for objeto in objetos:
            if objeto.id == id:
                objetos.remove(objeto)
                cls.salvar(objetos)
                return

    @classmethod
    def from_dict(cls, dados):
        raise NotImplementedError(
            "O método from_dict deve ser implementado na subclasse!"
        )

    @classmethod
    def to_dict(cls, objeto):
        raise NotImplementedError(
            "O método to_dict deve ser implementado na subclasse!"
        )