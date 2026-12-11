class Entregador:
    def __init__(self, id, nome, email, fone, senha=""):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self.senha = senha

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor.strip():
            raise ValueError("O nome não pode ser vazio!")
        self.__nome = valor.strip()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        if not valor.strip():
            raise ValueError("O e-mail não pode ser vazio!")
        self.__email = valor.strip().lower()

    @property
    def fone(self):
        return self.__fone

    @fone.setter
    def fone(self, valor):
        self.__fone = valor

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, valor):
        if not valor.strip():
            raise ValueError("A senha não pode ser vazia!")
        self.__senha = valor