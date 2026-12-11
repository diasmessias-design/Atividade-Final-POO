import streamlit as st
import pandas as pd

from services import Service
from model import Venda
from templates.listar_produtos_ui import ListarProdutosUI


class DashboardVendasUI:

    @staticmethod
    def exibir_indicadores(dados):

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Faturamento total",
                ListarProdutosUI.formatar_preco(
                    dados["faturamento"]
                )
            )

            st.metric(
                "Unidades vendidas",
                dados["unidades_vendidas"]
            )

        with col2:

            st.metric(
                "Total de vendas",
                dados["total_vendas"]
            )

            st.metric(
                "Ticket médio",
                ListarProdutosUI.formatar_preco(
                    dados["ticket_medio"]
                )
            )

    @staticmethod
    def exibir_faturamento(dados):

        st.subheader("Faturamento por dia")

        faturamento = dados["faturamento_diario"]

        if not faturamento:
            st.info("Nenhum faturamento registrado.")
            return

        tabela = pd.DataFrame([
            {
                "Data": data,
                "Faturamento": valor
            }
            for data, valor in faturamento.items()
        ])

        tabela["Data"] = pd.to_datetime(
            tabela["Data"],
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

        tabela = tabela.dropna(subset=["Data"])

        if tabela.empty:
            st.warning("Não foi possível interpretar as datas.")
            return

        tabela = tabela.sort_values("Data")

        st.bar_chart(
            tabela,
            x="Data",
            y="Faturamento",
            color="#3B82F6"
        )

    @staticmethod
    def exibir_situacoes(dados):

        st.subheader("Situação dos pedidos")

        situacoes = dados["situacoes"]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🛒 Realizados",
            situacoes[Venda.PEDIDO_REALIZADO]
        )

        col2.metric(
            "🚚 Enviados",
            situacoes[Venda.PEDIDO_ENVIADO]
        )

        col3.metric(
            "📦 Entregues",
            situacoes[Venda.PEDIDO_ENTREGUE]
        )

        tabela = pd.DataFrame([
            {
                "Situação": situacao,
                "Quantidade": quantidade
            }
            for situacao, quantidade in situacoes.items()
        ])

        st.bar_chart(
            tabela,
            x="Situação",
            y="Quantidade",
            color="#10B981"
        )

        total = dados["total_vendas"]

        if total > 0:

            entregues = situacoes[Venda.PEDIDO_ENTREGUE]

            percentual = entregues / total

            st.progress(
                percentual,
                text=f"Pedidos entregues: {percentual:.1%}"
            )

    @staticmethod
    def exibir_produtos(dados):

        st.subheader("Produtos mais vendidos")

        produtos = dados["produtos_vendidos"]

        if not produtos:
            st.info("Nenhum produto vendido.")
            return

        tabela = pd.DataFrame([
            {
                "Produto": (
                    f"{produto['descricao']} "
                    f"(#{produto['id']})"
                ),
                "Quantidade": produto["quantidade"]
            }
            for produto in produtos[:5]
        ])

        st.bar_chart(
            tabela,
            x="Produto",
            y="Quantidade",
            horizontal=True,
            sort="-Quantidade",
            color="#8B5CF6"
        )

        st.subheader("Ranking de produtos")

        ranking = []

        for posicao, produto in enumerate(produtos, start=1):

            ranking.append({
                "Posição": posicao,
                "Código": produto["id"],
                "Produto": produto["descricao"],
                "Unidades vendidas": produto["quantidade"],
                "Faturamento": (
                    ListarProdutosUI.formatar_preco(
                        produto["faturamento"]
                    )
                )
            })

        st.dataframe(
            ranking,
            hide_index=True
        )

    @staticmethod
    def main():

        if st.session_state.get("tipo_usuario") != "admin":
            st.error("Acesso não autorizado!")
            return

        st.title("Dashboard de Vendas")

        st.caption(
            "Acompanhe o desempenho comercial "
            "do sistema de comércio eletrônico."
        )

        dados = Service.venda_dashboard()

        DashboardVendasUI.exibir_indicadores(dados)

        if dados["total_vendas"] == 0:
            st.info("Nenhuma venda registrada até o momento.")
            return

        st.divider()

        DashboardVendasUI.exibir_faturamento(dados)

        st.divider()

        DashboardVendasUI.exibir_situacoes(dados)

        st.divider()

        DashboardVendasUI.exibir_produtos(dados)