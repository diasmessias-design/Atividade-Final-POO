import streamlit as st
from services import Service


class ReajustarProdutoUI:

    @staticmethod
    def main():
        st.title("Reajuste de Preços")
        ReajustarProdutoUI.reajustar()


    @staticmethod
    def reajustar():
        st.subheader("Reajustar Preços dos Produtos")

        produtos = Service.produto_listar()

        if len(produtos) == 0:
            st.info("Nenhum produto cadastrado.")
            return

        with st.form("form_reajustar_produto"):
            percentual = st.number_input(
                "Percentual de reajuste (%)",
                min_value=-100.0,
                value=0.0,
                step=1.0,
                format="%.2f"
            )

            st.warning(
                "O reajuste será aplicado a todos os produtos."
            )

            confirmar = st.form_submit_button(
                "Confirmar reajuste"
            )

        if confirmar:
            try:
                Service.produto_reajustar(percentual)

                st.success("Preços reajustados com sucesso!")

            except ValueError as erro:
                st.error(str(erro))
