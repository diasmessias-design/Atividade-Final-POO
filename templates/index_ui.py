import streamlit as st
from services import Service

from .login_ui import LoginUI
from .abrir_conta_ui import AbrirContaUI
from .manter_cliente_ui import ManterClienteUI
from .manter_categoria_ui import ManterCategoriaUI
from .manter_produto_ui import ManterProdutoUI
from .reajustar_produto_ui import ReajustarProdutoUI
from .listar_produtos_ui import ListarProdutosUI
from .inserir_carrinho_ui import InserirCarrinhoUI
from .visualizar_carrinho_ui import VisualizarCarrinhoUI
from .comprar_carrinho_ui import ComprarCarrinhoUI
from .minhas_compras_ui import MinhasComprasUI
from .listar_vendas_ui import ListarVendasUI
from .visualizar_perfil_ui import VisualizarPerfilUI
from .manter_entregador_ui import ManterEntregadorUI
from .distribuir_entrega_ui import DistribuirEntregaUI
from .minhas_entregas_ui import MinhasEntregasUI
from .dashboard_vendas_ui import DashboardVendasUI


class IndexUI:

    @staticmethod
    def main():
        st.sidebar.title("Comércio Eletrônico")

        if "usuario" not in st.session_state:
            st.session_state["usuario"] = None

        if "tipo_usuario" not in st.session_state:
            st.session_state["tipo_usuario"] = None

        if "carrinho" not in st.session_state:
            st.session_state["carrinho"] = {}

        usuario = st.session_state["usuario"]
        tipo = st.session_state["tipo_usuario"]

        if usuario is None:
            IndexUI.menu_visitante()

        elif tipo == "admin":
            IndexUI.menu_admin()

        elif tipo == "cliente":
            IndexUI.menu_cliente()

        elif tipo == "entregador":
            IndexUI.menu_entregador()

        else:
            st.session_state.clear()
            st.rerun()


    @staticmethod
    def menu_visitante():
        opcao = st.sidebar.selectbox(
            "Selecione uma opção",
            ["Entrar no sistema", "Abrir conta"]
        )

        if opcao == "Entrar no sistema":
            LoginUI.main()

        elif opcao == "Abrir conta":
            AbrirContaUI.main()

    @staticmethod
    def menu_admin():

        usuario = st.session_state["usuario"]

        st.sidebar.write(f"Olá, {usuario.nome}!")
        st.sidebar.caption("Perfil: Administrador")

        opcao = st.sidebar.selectbox(
            "Selecione uma opção",
            [
                "Início",
                "Clientes",
                "Entregadores",
                "Categorias",
                "Produtos",
                "Reajustar Preços",
                "Listar Vendas",
                "Distribuir Entregas",
                "Dashboard de Vendas"
            ]
        )

        if st.sidebar.button(
            "Sair do sistema",
            key="logout_admin"
        ):
            IndexUI.logout()

        if opcao == "Início":
            st.title("Sistema de Comércio Eletrônico")
            st.write(f"Bem-vindo, {usuario.nome}!")
            st.info("Área administrativa")

        elif opcao == "Clientes":
            ManterClienteUI.main()

        elif opcao == "Entregadores":
            ManterEntregadorUI.main()

        elif opcao == "Categorias":
            ManterCategoriaUI.main()

        elif opcao == "Produtos":
            ManterProdutoUI.main()

        elif opcao == "Reajustar Preços":
            ReajustarProdutoUI.main()

        elif opcao == "Listar Vendas":
            ListarVendasUI.main()

        elif opcao == "Distribuir Entregas":
            DistribuirEntregaUI.main()

        elif opcao == "Dashboard de Vendas":
            DashboardVendasUI.main()

            
    @staticmethod
    def menu_cliente():
        usuario = st.session_state["usuario"]

        st.sidebar.write(f"Olá, {usuario.nome}!")
        st.sidebar.caption("Perfil: Cliente")

        opcao = st.sidebar.selectbox(
            "Selecione uma opção",
            [
                "Início",
                "Meu Perfil",
                "Listar Produtos",
                "Inserir no Carrinho",
                "Visualizar Carrinho",
                "Comprar Carrinho",
                "Minhas Compras"
            ]
        )

        if st.sidebar.button(
            "Sair do sistema", key="logout_cliente"
        ):
            IndexUI.logout()

        if opcao == "Início":
            st.title("Sistema de Comércio Eletrônico")
            st.write(f"Bem-vindo, {usuario.nome}!")

        elif opcao == "Meu Perfil":
            VisualizarPerfilUI.main()

        elif opcao == "Listar Produtos":
            ListarProdutosUI.main()

        elif opcao == "Inserir no Carrinho":
            InserirCarrinhoUI.main()

        elif opcao == "Visualizar Carrinho":
            VisualizarCarrinhoUI.main()

        elif opcao == "Comprar Carrinho":
            ComprarCarrinhoUI.main()

        elif opcao == "Minhas Compras":
            MinhasComprasUI.main()


    @staticmethod
    def menu_entregador():
        usuario = st.session_state["usuario"]

        st.sidebar.write(f"Olá, {usuario.nome}!")
        st.sidebar.caption("Perfil: Entregador")

        opcao = st.sidebar.selectbox(
            "Selecione uma opção",
            [
                "Início",
                "Meu Perfil",
                "Minhas Entregas"
            ]
        )

        if st.sidebar.button(
            "Sair do sistema",
            key="logout_entregador"
        ):
            IndexUI.logout()

        if opcao == "Início":
            st.title("Sistema de Comércio Eletrônico")
            st.write(f"Bem-vindo, {usuario.nome}!")
            st.info("Área do entregador")

        elif opcao == "Meu Perfil":
            VisualizarPerfilUI.main()

        elif opcao == "Minhas Entregas":
            MinhasEntregasUI.main()
    @staticmethod
    def logout():
        usuario = st.session_state.get("usuario")
        tipo = st.session_state.get("tipo_usuario")

        if usuario is not None and tipo == "cliente":
            Service.carrinho_esvaziar(usuario.id)

        st.session_state.clear()
        st.rerun()