
import streamlit as st
from services import Service
from model import Venda
from templates.listar_produtos_ui import ListarProdutosUI


class MinhasComprasUI:

    @staticmethod
    def exibir_item(item):

        produto = Service.produto_listar_id(
            item.idProduto
        )

        with st.container(border=True):

            col_imagem, col_dados, col_subtotal = st.columns(
                [1, 3, 1.5],
                vertical_alignment="center"
            )

            with col_imagem:

                caminho = None

                if produto is not None:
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

                st.subheader(item.descricao)

                st.caption(f"Código: {item.idProduto}")

                preco = ListarProdutosUI.formatar_preco(
                    item.preco
                )

                st.write(f"Preço unitário: {preco}")

                st.write(f"Quantidade: {item.quantidade}")

            with col_subtotal:

                subtotal = ListarProdutosUI.formatar_preco(
                    item.subtotal
                )

                st.metric("Subtotal", subtotal)

    @staticmethod
    def exibir_situacao_entrega(venda):

        if venda.situacao == Venda.PEDIDO_REALIZADO:
            st.warning("🛒 Pedido realizado")

        elif venda.situacao == Venda.PEDIDO_ENVIADO:
            st.info("🚚 Pedido enviado")

        elif venda.situacao == Venda.PEDIDO_ENTREGUE:
            st.success("📦 Pedido entregue")

        if venda.idEntregador is not None:

            entregador = Service.entregador_listar_id(
                venda.idEntregador
            )

            if entregador is not None:
                st.caption(
                    f"Entregador responsável: {entregador.nome}"
                )
            else:
                st.caption("Entregador não encontrado.")

        else:
            st.caption("Entregador: Aguardando atribuição")

    @staticmethod
    def main():

        if st.session_state.get("tipo_usuario") != "cliente":
            st.error("Acesso não autorizado!")
            return

        st.title("Minhas compras")

        usuario = st.session_state["usuario"]

        vendas = Service.venda_listar_cliente(
            usuario.id
        )

        if not vendas:
            st.info("Você ainda não realizou compras.")
            return

        st.caption(
            f"{len(vendas)} compra(s) realizada(s)"
        )

        for venda in reversed(vendas):

            total = ListarProdutosUI.formatar_preco(
                venda.total
            )

            with st.expander(
                f"Pedido nº {venda.id} - "
                f"{venda.data} - "
                f"{total} - "
                f"{venda.situacao}"
            ):

                MinhasComprasUI.exibir_situacao_entrega(
                    venda
                )

                st.divider()

                for item in venda.itens:

                    MinhasComprasUI.exibir_item(item)

                st.divider()

                st.metric("Valor total da compra", total)