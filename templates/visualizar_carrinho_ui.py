import streamlit as st
from services import Service
from templates.listar_produtos_ui import ListarProdutosUI


class VisualizarCarrinhoUI:

    @staticmethod
    def exibir_item(produto, quantidade):

        subtotal = round(produto.preco * quantidade, 2)

        with st.container(border=True):

            col_imagem, col_dados, col_subtotal = st.columns(
                [1, 3, 1.5],
                vertical_alignment="center"
            )

            with col_imagem:

                caminho = Service.produto_caminho_imagem(
                    produto.imagem
                )

                imagem = ListarProdutosUI.preparar_imagem(
                    caminho
                )

                if imagem is not None:
                    st.image(
                        imagem,
                        width=160,
                        output_format="PNG"
                    )
                else:
                    st.caption("Imagem não disponível.")

            with col_dados:

                st.subheader(produto.descricao)

                st.caption(f"Código: {produto.id}")

                preco = ListarProdutosUI.formatar_preco(
                    produto.preco
                )

                st.write(f"Preço unitário: {preco}")

                st.write(f"Quantidade: {quantidade}")

            with col_subtotal:

                valor = ListarProdutosUI.formatar_preco(
                    subtotal
                )

                st.metric("Subtotal", valor)

    @staticmethod
    def main():
        st.title("Meu carrinho")

        carrinho = st.session_state["carrinho"]

        if not carrinho:
            st.info("Seu carrinho está vazio.")
            return

        try:
            itens = Service.carrinho_listar(carrinho)

            total = Service.carrinho_total(carrinho)

            st.caption(
                f"{len(itens)} produtos diferentes no carrinho"
            )

            for id_produto, quantidade in carrinho.items():

                produto = Service.produto_listar_id(
                    id_produto
                )

                if produto is not None:
                    VisualizarCarrinhoUI.exibir_item(
                        produto,
                        quantidade
                    )

        except ValueError as erro:
            st.error(str(erro))
            return

        st.divider()

        st.metric(
            "Valor total",
            ListarProdutosUI.formatar_preco(total)
        )

        if st.button("Esvaziar carrinho"):
            try:
                usuario = st.session_state["usuario"]

                Service.carrinho_esvaziar(usuario.id)

            except ValueError as erro:
                st.error(str(erro))

            else:
                st.rerun()