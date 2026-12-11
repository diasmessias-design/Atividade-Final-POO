import streamlit as st
from services import Service
from model import Venda


class ListarVendasUI:

    @staticmethod
    def main():
        if st.session_state.get("tipo_usuario") != "admin":
            st.error("Acesso não autorizado!")
            return

        st.title("Lista de vendas")

        vendas = Service.venda_listar()

        if not vendas:
            st.info("Nenhuma venda realizada.")
            return

        clientes = Service.cliente_listar()
        entregadores = Service.entregador_listar()

        nomes = {
            cliente.id: cliente.nome
            for cliente in clientes
        }

        nomes_entregadores = {
            entregador.id: entregador.nome
            for entregador in entregadores
        }

        st.metric("Quantidade de vendas", len(vendas))

        total = sum(venda.total for venda in vendas)

        st.metric("Total de vendas", f"R$ {total:.2f}")

        st.divider()

        for venda in reversed(vendas):
            nome = nomes.get(
                venda.idCliente, "Cliente não encontrado"
            )

            nome_entregador = nomes_entregadores.get(
                venda.idEntregador,
                "Não atribuído"
            )

            with st.expander(
                f"Pedido {venda.id} - "
                f"{nome} - "
                f"R$ {venda.total:.2f} - "
                f"{venda.situacao}"
            ):
                st.write(f"Cliente: {nome}")
                st.write(f"Data: {venda.data}")

                if venda.situacao == Venda.PEDIDO_REALIZADO:
                    st.warning(venda.situacao)

                elif venda.situacao == Venda.PEDIDO_ENVIADO:
                    st.info(venda.situacao)

                elif venda.situacao == Venda.PEDIDO_ENTREGUE:
                    st.success(venda.situacao)

                st.write(
                    f"Entregador: {nome_entregador}"
                )

                dados = []

                for item in venda.itens:
                    dados.append({
                        "Produto": item.descricao,
                        "Quantidade": item.quantidade,
                        "Preço": item.preco,
                        "Subtotal": item.subtotal
                    })

                st.dataframe(dados, hide_index=True)

                st.write(
                    f"Valor total: R$ {venda.total:.2f}"
                )