import streamlit as st
from services import Service


class ManterEntregadorUI:

    @staticmethod
    def main():
        if st.session_state.get("tipo_usuario") != "admin":
            st.error("Acesso não autorizado!")
            return

        st.title("Cadastro de Entregadores")

        if "entregador_mensagem" in st.session_state:
            st.success(
                st.session_state.pop("entregador_mensagem")
            )

        opcao = st.selectbox(
            "Selecione uma operação",
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        if opcao == "Listar":
            ManterEntregadorUI.listar()

        elif opcao == "Inserir":
            ManterEntregadorUI.inserir()

        elif opcao == "Atualizar":
            ManterEntregadorUI.atualizar()

        elif opcao == "Excluir":
            ManterEntregadorUI.excluir()

    @staticmethod
    def listar():
        st.subheader("Lista de Entregadores")

        entregadores = Service.entregador_listar()

        if not entregadores:
            st.info("Nenhum entregador cadastrado.")
            return

        dados = []

        for entregador in entregadores:
            dados.append({
                "ID": entregador.id,
                "Nome": entregador.nome,
                "E-mail": entregador.email,
                "Telefone": entregador.fone
            })

        st.dataframe(dados, use_container_width=True)

    @staticmethod
    def inserir():
        st.subheader("Inserir Entregador")

        with st.form("form_inserir_entregador"):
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
                Service.entregador_inserir(
                    nome, email, fone, senha
                )

                st.success(
                    "Entregador inserido com sucesso!"
                )

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def atualizar():
        st.subheader("Atualizar Entregador")

        entregadores = Service.entregador_listar()

        if not entregadores:
            st.info("Nenhum entregador cadastrado.")
            return

        entregador = st.selectbox(
            "Selecione o entregador",
            entregadores,
            format_func=lambda e: f"{e.id} - {e.nome}"
        )

        with st.form(
            f"form_atualizar_entregador_{entregador.id}"
        ):
            nome = st.text_input(
                "Nome", value=entregador.nome
            )

            email = st.text_input(
                "E-mail", value=entregador.email
            )

            fone = st.text_input(
                "Telefone", value=entregador.fone
            )

            confirmar = st.form_submit_button("Atualizar")

        if confirmar:
            try:
                Service.entregador_atualizar(
                    entregador.id, nome, email, fone
                )

                st.session_state["entregador_mensagem"] = (
                    "Entregador atualizado com sucesso!"
                )

                st.rerun()

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def excluir():
        st.subheader("Excluir Entregador")

        entregadores = Service.entregador_listar()

        if not entregadores:
            st.info("Nenhum entregador cadastrado.")
            return

        entregador = st.selectbox(
            "Selecione o entregador para excluir",
            entregadores,
            format_func=lambda e: f"{e.id} - {e.nome}"
        )

        st.warning(
            f"Você está prestes a excluir o entregador: "
            f"{entregador.nome}"
        )

        if st.button("Confirmar Exclusão"):
            try:
                Service.entregador_excluir(entregador.id)

                st.session_state["entregador_mensagem"] = (
                    "Entregador excluído com sucesso!"
                )

                st.rerun()

            except ValueError as erro:
                st.error(str(erro))