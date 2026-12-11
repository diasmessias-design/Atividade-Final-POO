import streamlit as st
from services import Service


class ManterClienteUI:

    @staticmethod
    def main():
        st.title("Cadastro de Clientes")

        opcao = st.selectbox(
            "Selecione uma operação",
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        if opcao == "Listar":
            ManterClienteUI.listar()
        elif opcao == "Inserir":
            ManterClienteUI.inserir()
        elif opcao == "Atualizar":
            ManterClienteUI.atualizar()
        elif opcao == "Excluir":
            ManterClienteUI.excluir()

    @staticmethod
    def listar():
        st.subheader("Lista de Clientes")

        clientes = Service.cliente_listar()

        if len(clientes) == 0:
            st.info("Nenhum cliente cadastrado.")
        else:
            dados = []

            for cliente in clientes:
                dados.append({
                    "ID": cliente.id,
                    "Nome": cliente.nome,
                    "E-mail": cliente.email,
                    "Telefone": cliente.fone
                })
            st.dataframe(dados, use_container_width=True)

    @staticmethod
    def inserir():
        st.subheader("Inserir Cliente")

        with st.form("form_inserir_cliente"):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")

            senha = st.text_input(
                "Senha", type="password"
            )

            confirmar_senha = st.text_input(
                "Confirme a senha", type="password"
            )

            confirmar = st.form_submit_button("Inserir")

        if confirmar:
            if senha != confirmar_senha:
                st.error("As senhas não coincidem!")
                return

            try:
                Service.cliente_abrir_conta(
                    nome, email, fone, senha
                )

                st.success("Cliente inserido com sucesso!")

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def atualizar():
        st.subheader("Atualizar Cliente")

        clientes = Service.cliente_listar()

        if len(clientes) == 0:
            st.info("Nenhum cliente cadastrado.")
            return
        cliente = st.selectbox(
            "Selecione o cliente",
            clientes,
            format_func=lambda c: f"{c.id} - {c.nome}"
        )
        with st.form("form_atualizar_cliente"):
            nome = st.text_input("Nome", value=cliente.nome)
            email = st.text_input("E-mail", value=cliente.email)
            fone = st.text_input("Telefone", value=cliente.fone)

            confirmar = st.form_submit_button("Atualizar")

        if confirmar:
            if nome.strip() and email.strip() and fone.strip():
                try:
                    Service.cliente_atualizar(
                        cliente.id,
                        nome.strip(),
                        email.strip(),
                        fone.strip()
                    )

                    st.success(
                        "Cliente atualizado com sucesso!"
                    )

                except ValueError as erro:
                    st.error(str(erro))

            else:
                st.error("Preencha todos os campos.")

    @staticmethod
    def excluir():
        st.subheader("Excluir Cliente")

        clientes = [
            c for c in Service.cliente_listar()
            if c.email.strip().lower() != "admin"
        ]

        if not clientes:
            st.info("Nenhum cliente disponível para exclusão.")
            return

        cliente = st.selectbox(
            "Selecione o cliente para excluir",
            clientes,
            format_func=lambda c: f"{c.id} - {c.nome}"
        )

        st.warning(
            f"Você está prestes a excluir o cliente: "
            f"{cliente.nome}"
        )

        if st.button("Confirmar Exclusão"):
            try:
                Service.cliente_excluir(cliente.id)
                st.success("Cliente excluído com sucesso!")

            except ValueError as erro:
                st.error(str(erro))
