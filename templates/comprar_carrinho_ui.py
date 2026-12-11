import streamlit as st
from services import Service


class ComprarCarrinhoUI:

    @staticmethod
    def main():
        st.title("Comprar carrinho")

        carrinho = st.session_state["carrinho"]
        usuario = st.session_state["usuario"]

        if not carrinho:
            st.info("Seu carrinho está vazio.")
            return

        try:
            itens = Service.carrinho_listar(carrinho)

            total = Service.carrinho_total(carrinho)

        except ValueError as erro:
            st.error(str(erro))
            return

        st.dataframe(itens, hide_index=True)

        st.metric("Valor total", f"R$ {total:.2f}")

        if st.button("Confirmar compra"):
            try:
                venda = Service.carrinho_comprar(
                    usuario.id, carrinho
                )

            except ValueError as erro:
                st.error(str(erro))

            else:
                st.success("Compra realizada com sucesso!")

                st.write(f"Número do pedido: {venda.id}")
                st.write(f"Data: {venda.data}")
                st.write(f"Total: R$ {venda.total:.2f}")
