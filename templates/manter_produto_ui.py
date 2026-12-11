import streamlit as st
from services import Service


class ManterProdutoUI:

    @staticmethod
    def main():
        st.title("Cadastro de Produtos")

        opcao = st.selectbox(
            "Selecione uma operação",
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        if opcao == "Listar":
            ManterProdutoUI.listar()
        elif opcao == "Inserir":
            ManterProdutoUI.inserir()
        elif opcao == "Atualizar":
            ManterProdutoUI.atualizar()
        elif opcao == "Excluir":
            ManterProdutoUI.excluir()

    @staticmethod
    def listar():
        st.subheader("Lista de Produtos")

        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()

        if len(produtos) == 0:
            st.info("Nenhum produto cadastrado")
            return

        dados = []

        for produto in produtos:
            nome_categoria = "Sem categoria"

            for categoria in categorias:
                if categoria.id == produto.idCategoria:
                    nome_categoria = categoria.descricao
                    break

            caminho = Service.produto_caminho_imagem(
                produto.imagem
            )

            dados.append({
                "ID": produto.id,
                "Descrição": produto.descricao,
                "Preço": produto.preco,
                "Estoque": produto.estoque,
                "Categoria": nome_categoria,
                "Imagem": "Sim" if caminho else "Não"
            })

        st.dataframe(dados, use_container_width=True)

        st.subheader("Imagens cadastradas")

        produto = st.selectbox(
            "Selecione um produto para visualizar",
            produtos,
            format_func=lambda p: f"{p.id} - {p.descricao}",
            key="visualizar_imagem_admin"
        )

        caminho = Service.produto_caminho_imagem(
            produto.imagem
        )

        if caminho:
            st.image(
                caminho,
                caption=produto.descricao,
                width=400,
                output_format="PNG"
            )
        else:
            st.info("Produto sem imagem cadastrada.")

    @staticmethod
    def inserir():
        st.subheader("Inserir Produto")

        categorias = Service.categoria_listar()

        if len(categorias) == 0:
            st.warning("Cadastre uma categoria primeiro.")
            return

        imagem = st.file_uploader(
            "Selecione a imagem do produto",
            type=["jpg", "jpeg", "png", "webp"],
            key="imagem_inserir_produto"
        )

        if imagem is not None:
            try:
                st.image(
                    imagem.getvalue(),
                    caption="Pré-visualização da imagem",
                    width=400,
                    output_format="PNG"
                )
            except Exception:
                st.warning("Não foi possível visualizar a imagem.")

        with st.form("form_inserir_produto"):
            descricao = st.text_input("Descrição")

            preco = st.number_input(
                "Preço",
                min_value=0.0,
                step=0.01,
                format="%.2f"
            )

            estoque = st.number_input(
                "Estoque",
                min_value=0,
                step=1
            )

            categoria = st.selectbox(
                "Categoria",
                categorias,
                format_func=lambda c: c.descricao
            )

            confirmar = st.form_submit_button("Inserir")

        if confirmar:
            try:
                Service.produto_inserir(
                    descricao.strip(),
                    preco,
                    estoque,
                    categoria.id,
                    imagem.getvalue()
                    if imagem is not None else None
                )

                st.success("Produto inserido com sucesso!")

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def atualizar():
        st.subheader("Atualizar Produto")

        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()

        if len(produtos) == 0:
            st.info("Nenhum produto cadastrado")
            return

        if len(categorias) == 0:
            st.warning("Nenhuma categoria cadastrada")
            return

        produto = st.selectbox(
            "Selecione o produto",
            produtos,
            format_func=lambda p: f"{p.id} - {p.descricao}"
        )

        caminho = Service.produto_caminho_imagem(
            produto.imagem
        )

        if caminho:
            st.image(
                caminho,
                caption="Imagem atual do produto",
                width=400,
                output_format="PNG"
            )
        else:
            st.info("Produto sem imagem cadastrada.")

        nova_imagem = st.file_uploader(
            "Selecione uma nova imagem (opcional)",
            type=["jpg", "jpeg", "png", "webp"],
            key=f"imagem_atualizar_{produto.id}"
        )

        if nova_imagem is not None:
            try:
                st.image(
                    nova_imagem.getvalue(),
                    caption="Pré-visualização da nova imagem",
                    width=400,
                    output_format="PNG"
                )
            except Exception:
                st.warning("Não foi possível visualizar a imagem.")

        indice = 0

        for i, categoria in enumerate(categorias):
            if categoria.id == produto.idCategoria:
                indice = i
                break

        with st.form(f"form_atualizar_produto_{produto.id}"):
            descricao = st.text_input(
                "Descrição",
                value=produto.descricao
            )

            preco = st.number_input(
                "Preço",
                min_value=0.0,
                value=float(produto.preco),
                step=0.01,
                format="%.2f"
            )

            estoque = st.number_input(
                "Estoque",
                min_value=0,
                value=produto.estoque,
                step=1
            )

            categoria = st.selectbox(
                "Categoria",
                categorias,
                index=indice,
                format_func=lambda c: c.descricao
            )

            confirmar = st.form_submit_button("Atualizar")

        if confirmar:
            try:
                Service.produto_atualizar(
                    produto.id,
                    descricao.strip(),
                    preco,
                    estoque,
                    categoria.id,
                    nova_imagem.getvalue()
                    if nova_imagem is not None else None
                )

                st.success("Produto atualizado com sucesso!")

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def excluir():
        st.subheader("Excluir Produto")

        produtos = Service.produto_listar()

        if len(produtos) == 0:
            st.info("Nenhum produto cadastrado.")
            return

        produto = st.selectbox(
            "Selecione o produto para excluir",
            produtos,
            format_func=lambda p: f"{p.id} - {p.descricao}"
        )

        caminho = Service.produto_caminho_imagem(
            produto.imagem
        )

        if caminho:
            st.image(
                caminho,
                caption=produto.descricao,
                width=400,
                output_format="PNG"
            )

        st.warning(
            f"Você está prestes a excluir o produto: "
            f"{produto.descricao}"
        )

        if st.button("Confirmar Exclusão"):
            try:
                Service.produto_excluir(produto.id)

                st.success("Produto excluído com sucesso!")

            except ValueError as erro:
                st.error(str(erro))