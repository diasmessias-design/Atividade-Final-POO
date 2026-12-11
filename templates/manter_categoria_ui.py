import streamlit as st
from services import Service


class ManterCategoriaUI:

    @staticmethod
    def main():
        st.title("Cadastro de Categorias")

        opcao = st.selectbox(
            "Selecione uma operação",
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        if opcao == "Listar":
            ManterCategoriaUI.listar()
        elif opcao == "Inserir":
            ManterCategoriaUI.inserir()
        elif opcao == "Atualizar":
            ManterCategoriaUI.atualizar()
        elif opcao == "Excluir":
            ManterCategoriaUI.excluir()

    @staticmethod
    def listar():
        st.subheader("Lista de Categorias")

        categorias = Service.categoria_listar()

        if len(categorias) == 0:
            st.info("Nenhuma categoria cadastrada")
        else:
            dados = []

            for categoria in categorias:
                dados.append({
                    "ID": categoria.id,
                    "Descrição": categoria.descricao
                })
            st.dataframe(dados, use_container_width=True)

    @staticmethod
    def inserir():
        st.subheader("Inserir Categoria")

        with st.form("form_inserir_categoria"):
            descricao = st.text_input("Descrição")
            confirmar = st.form_submit_button("Inserir")

    
        if confirmar:
            try:
                Service.categoria_inserir(descricao.strip())
                st.success("Categoria inserida com sucesso!")

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def atualizar():
        st.subheader("Atualizar Categoria")

        categorias = Service.categoria_listar()

        if len(categorias) == 0:
            st.info("Nenhuma categoria cadastrada.")
            return
        categoria = st.selectbox(
            "Selecione a categoria",
            categorias,
            format_func=lambda c: f"{c.id} - {c.descricao}"
        )
        with st.form("form_atualizar_categoria"):
            descricao = st.text_input(
                "Descrição",
                value=categoria.descricao
            )
            confirmar = st.form_submit_button("Atualizar")

    
        if confirmar:
            try:
                Service.categoria_atualizar(
                    categoria.id,
                    descricao.strip()
                )

                st.success("Categoria atualizada com sucesso!")

            except ValueError as erro:
                st.error(str(erro))


    @staticmethod
    def excluir():
        st.subheader("Excluir Categoria")

        categorias = Service.categoria_listar()

        if len(categorias) == 0:
            st.info("Nenhuma categoria cadastrada")
            return

        categoria = st.selectbox(
            "Selecione a categoria para excluir",
            categorias,
            format_func=lambda c: f"{c.id} - {c.descricao}"
        )

        st.warning(
            f"Você está prestes a excluir a categoria: "
            f"{categoria.descricao}"
        )
    
        if st.button("Confirmar Exclusão"):
            try:
                Service.categoria_excluir(categoria.id)
                st.success("Categoria excluída com sucesso!")

            except ValueError as erro:
                st.error(str(erro))
