import streamlit as st
from services import Service


class LoginUI:

    @staticmethod
    def main():
        st.title("Entrar no sistema")

        with st.form("form_login"):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")

            confirmar = st.form_submit_button("Entrar")

        if confirmar:
            if not email.strip() or not senha:
                st.error("Preencha todos os campos!")
                return

            try:
                cliente = Service.cliente_autenticar(
                    email, senha
                )

                if cliente is not None:

                    if cliente.email.strip().lower() == "admin":
                        st.session_state["tipo_usuario"] = "admin"

                    else:
                        st.session_state["tipo_usuario"] = "cliente"

                        st.session_state["carrinho"] = (
                            Service.carrinho_obter(cliente.id)
                        )

                    st.session_state["usuario"] = cliente
                    st.rerun()

                else:
                    entregador = Service.entregador_autenticar(
                        email, senha
                    )

                    if entregador is not None:
                        st.session_state["usuario"] = entregador
                        st.session_state["tipo_usuario"] = "entregador"
                        st.rerun()

                    else:
                        st.error("E-mail ou senha incorretos!")

            except ValueError as erro:
                st.error(str(erro))