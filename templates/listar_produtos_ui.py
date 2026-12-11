import streamlit as st
from PIL import Image, ImageOps
from services import Service


class ListarProdutosUI:

    @staticmethod
    def preparar_imagem(caminho):
        largura = 800
        altura = 500

        if not caminho:
            return None

        try:
            with Image.open(caminho) as arquivo:
                imagem = ImageOps.exif_transpose(arquivo)
                imagem = imagem.convert("RGBA")

                limites = imagem.getchannel("A").getbbox()

                if limites:
                    imagem = imagem.crop(limites)

                imagem.thumbnail(
                    (largura - 30, altura - 30),
                    Image.Resampling.LANCZOS
                )

                fundo = Image.new(
                    "RGBA",
                    (largura, altura),
                    (0, 0, 0, 0)
                )

                x = (largura - imagem.width) // 2
                y = (altura - imagem.height) // 2

                fundo.alpha_composite(imagem, (x, y))

                return fundo

        except OSError:
            return None

    @staticmethod
    def formatar_preco(valor):
        preco = f"{valor:,.2f}"
        preco = preco.replace(",", "X")
        preco = preco.replace(".", ",")
        preco = preco.replace("X", ".")

        return f"R$ {preco}"

    @staticmethod
    def exibir_produto(produto):

        with st.container(border=True, gap="small"):

            caminho = Service.produto_caminho_imagem(
                produto.imagem
            )

            imagem = ListarProdutosUI.preparar_imagem(
                caminho
            )

            if imagem is not None:
                st.image(
                    imagem,
                    width="stretch",
                    output_format="PNG"
                )
            else:
                st.info("Imagem não disponível.")

            st.markdown(f"**{produto.descricao}**")

            categoria = Service.categoria_listar_id(
                produto.idCategoria
            )

            st.caption(
                categoria.descricao
                if categoria else "Sem categoria"
            )

            preco = ListarProdutosUI.formatar_preco(
                produto.preco
            )

            st.markdown(f"### {preco}")

            if produto.estoque == 0:
                st.markdown(
                    ":red[● Produto esgotado]"
                )

            elif produto.estoque == 1:
                st.markdown(
                    ":orange[● Última unidade!]"
                )

            else:
                st.markdown(
                    f":green[● {produto.estoque} "
                    f"unidades em estoque]"
                )

            st.caption(f"Código: {produto.id}")
            
    @staticmethod
    def main():
        st.title("Catálogo de Produtos")

        produtos = Service.produto_listar()

        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return

        st.caption(f"{len(produtos)} produtos cadastrados")

        for inicio in range(0, len(produtos), 3):

            colunas = st.columns(3)

            produtos_linha = produtos[inicio:inicio + 3]

            for coluna, produto in zip(
                colunas, produtos_linha
            ):
                with coluna:
                    ListarProdutosUI.exibir_produto(produto)