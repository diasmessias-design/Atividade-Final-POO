import streamlit as st
from services import Service


class AbrirContaUI:

    @staticmethod
    def main():
        st.title("Abrir conta")

        with st.form("form_abrir_conta"):
            tipo = st.selectbox(
                "Tipo de conta",
                ["Cliente", "Entregador"]
            )

            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")

            senha = st.text_input(
                "Senha", type="password"
            )

            confirmar_senha = st.text_input(
                "Confirme a senha", type="password"
            )

            confirmar = st.form_submit_button(
                "Cadastrar"
            )

        if confirmar:
            if senha != confirmar_senha:
                st.error("As senhas não coincidem!")
                return

            try:
                if tipo == "Cliente":
                    Service.cliente_abrir_conta(
                        nome, email, fone, senha
                    )

                elif tipo == "Entregador":
                    Service.entregador_abrir_conta(
                        nome, email, fone, senha
                    )

                st.success("Conta criada com sucesso!")
                st.info(
                    "Selecione Entrar no sistema no menu lateral."
                )

            except ValueError as erro:
                st.error(str(erro))