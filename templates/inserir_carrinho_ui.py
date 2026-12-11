import streamlit as st
from services import Service


class InserirCarrinhoUI:

    @staticmethod
    def main():
        st.title("Inserir produto no carrinho")

        produtos = [
            p for p in Service.produto_listar()
            if p.estoque > 0
        ]

        if not produtos:
            st.info("Nenhum produto disponível.")
            return

        produto = st.selectbox(
            "Selecione um produto",
            produtos,
            format_func=lambda p: (
                f"{p.descricao} - R$ {p.preco:.2f}"
            )
        )

        st.write(f"Estoque disponível: {produto.estoque}")

        quantidade = st.number_input(
            "Quantidade",
            min_value=1,
            max_value=int(produto.estoque),
            value=1,
            step=1
        )

        if st.button("Adicionar ao carrinho"):
            try:
                Service.carrinho_inserir(
                    st.session_state["carrinho"],
                    produto.id,
                    quantidade
                )

                st.success(
                    "Produto adicionado ao carrinho!"
                )

            except ValueError as erro:
                st.error(str(erro))
