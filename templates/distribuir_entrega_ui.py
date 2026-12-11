import streamlit as st
from services import Service


class DistribuirEntregaUI:

    @staticmethod
    def main():
        if st.session_state.get("tipo_usuario") != "admin":
            st.error("Acesso não autorizado!")
            return

        st.title("Distribuir Entregas")

        if "entrega_mensagem" in st.session_state:
            st.success(
                st.session_state.pop("entrega_mensagem")
            )

        vendas = Service.venda_listar_pendentes()
        entregadores = Service.entregador_listar()

        if not vendas:
            st.info("Nenhum pedido aguardando distribuição.")
            return

        if not entregadores:
            st.warning("Nenhum entregador cadastrado.")
            return

        st.subheader("Selecionar pedido")

        venda = st.selectbox(
            "Pedido",
            vendas,
            format_func=lambda v: (
                f"Pedido #{v.id} - R$ {v.total:.2f}"
            )
        )

        cliente = Service.cliente_listar_id(venda.idCliente)

        st.write(f"**Pedido:** #{venda.id}")
        st.write(f"**Data:** {venda.data}")

        if cliente is not None:
            st.write(f"**Cliente:** {cliente.nome}")
            st.write(f"**Telefone:** {cliente.fone}")
        else:
            st.write("**Cliente:** Não encontrado")

        st.write(f"**Situação:** {venda.situacao}")

        st.subheader("Itens do pedido")

        dados = []

        for item in venda.itens:
            dados.append({
                "Produto": item.descricao,
                "Quantidade": item.quantidade,
                "Preço": f"R$ {item.preco:.2f}",
                "Subtotal": f"R$ {item.subtotal:.2f}"
            })

        st.dataframe(dados, use_container_width=True)

        st.write(f"**Total:** R$ {venda.total:.2f}")

        st.divider()

        st.subheader("Selecionar entregador")

        entregador = st.selectbox(
            "Entregador responsável",
            entregadores,
            format_func=lambda e: f"{e.id} - {e.nome}"
        )

        if st.button("Confirmar distribuição"):
            try:
                Service.venda_distribuir(
                    venda.id, entregador.id
                )

                st.session_state["entrega_mensagem"] = (
                    f"Pedido #{venda.id} atribuído "
                    f"ao entregador {entregador.nome}!"
                )

                st.rerun()

            except ValueError as erro:
                st.error(str(erro))