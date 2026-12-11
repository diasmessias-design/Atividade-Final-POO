import streamlit as st
from services import Service
from model import Venda


class MinhasEntregasUI:

    @staticmethod
    def main():
        if st.session_state.get("tipo_usuario") != "entregador":
            st.error("Acesso não autorizado!")
            return

        st.title("Minhas Entregas")

        usuario = st.session_state["usuario"]

        if "entrega_confirmada" in st.session_state:
            st.success(
                st.session_state.pop("entrega_confirmada")
            )

        try:
            vendas = Service.venda_listar_entregador(
                usuario.id
            )

        except ValueError as erro:
            st.error(str(erro))
            return

        if not vendas:
            st.info("Nenhuma entrega atribuída a você.")
            return

        pendentes = [
            v for v in vendas
            if v.situacao == Venda.PEDIDO_ENVIADO
        ]

        concluidas = [
            v for v in vendas
            if v.situacao == Venda.PEDIDO_ENTREGUE
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric("Total de entregas", len(vendas))
        col2.metric("Pendentes", len(pendentes))
        col3.metric("Concluídas", len(concluidas))

        st.divider()

        filtro = st.selectbox(
            "Filtrar entregas",
            [
                "Todas",
                "Pendentes",
                "Concluídas"
            ]
        )

        if filtro == "Pendentes":
            vendas = pendentes

        elif filtro == "Concluídas":
            vendas = concluidas

        if not vendas:
            st.info("Nenhuma entrega nesta situação.")
            return

        for venda in reversed(vendas):

            cliente = Service.cliente_listar_id(
                venda.idCliente
            )

            with st.expander(
                f"Pedido #{venda.id} - {venda.situacao}"
            ):
                st.write(f"Data: {venda.data}")

                if cliente is not None:
                    st.write(f"Cliente: {cliente.nome}")
                    st.write(f"Telefone: {cliente.fone}")
                else:
                    st.write("Cliente não encontrado.")

                if venda.situacao == Venda.PEDIDO_ENVIADO:
                    st.info("Pedido enviado")

                elif venda.situacao == Venda.PEDIDO_ENTREGUE:
                    st.success("Pedido entregue")

                dados = []

                for item in venda.itens:
                    dados.append({
                        "Produto": item.descricao,
                        "Quantidade": item.quantidade
                    })

                st.dataframe(dados, hide_index=True)

                st.write(
                    f"Valor do pedido: R$ {venda.total:.2f}"
                )

                if venda.situacao == Venda.PEDIDO_ENVIADO:

                    if st.button(
                        "Confirmar entrega",
                        key=f"confirmar_entrega_{venda.id}"
                    ):
                        try:
                            Service.venda_confirmar_entrega(
                                venda.id,
                                usuario.id
                            )

                            st.session_state["entrega_confirmada"] = (
                                f"Entrega do pedido #{venda.id} "
                                "confirmada com sucesso!"
                            )

                            st.rerun()

                        except ValueError as erro:
                            st.error(str(erro))