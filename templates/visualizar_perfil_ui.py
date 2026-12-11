import streamlit as st
from services import Service


class VisualizarPerfilUI:

    @staticmethod
    def main():
        st.title("Meu Perfil")

        usuario = st.session_state.get("usuario")
        tipo = st.session_state.get("tipo_usuario")

        if usuario is None or tipo not in ["cliente", "entregador"]:
            st.error("Acesso não autorizado!")
            return

        if "perfil_atualizado" in st.session_state:
            st.success(
                st.session_state.pop("perfil_atualizado")
            )

        st.caption(f"Perfil: {tipo.capitalize()}")

        with st.form("form_visualizar_perfil"):

            st.text_input(
                "ID",
                value=str(usuario.id),
                disabled=True
            )

            nome = st.text_input(
                "Nome",
                value=usuario.nome
            )

            email = st.text_input(
                "E-mail",
                value=usuario.email
            )

            fone = st.text_input(
                "Telefone",
                value=usuario.fone
            )

            confirmar = st.form_submit_button(
                "Salvar alterações"
            )

        if confirmar:
            try:
                if not nome.strip() or not email.strip() or not fone.strip():
                    raise ValueError("Preencha todos os campos!")

                if email.strip().lower() == "admin":
                    raise ValueError("E-mail reservado!")

                if tipo == "cliente":
                    Service.cliente_atualizar(
                        usuario.id, nome, email, fone
                    )

                    st.session_state["usuario"] = (
                        Service.cliente_listar_id(usuario.id)
                    )

                elif tipo == "entregador":
                    Service.entregador_atualizar(
                        usuario.id, nome, email, fone
                    )

                    st.session_state["usuario"] = (
                        Service.entregador_listar_id(usuario.id)
                    )

                st.session_state["perfil_atualizado"] = (
                    "Perfil atualizado com sucesso!"
                )

                st.rerun()

            except ValueError as erro:
                st.error(str(erro))