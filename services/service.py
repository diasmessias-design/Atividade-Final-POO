from pathlib import Path
from uuid import uuid4
from io import BytesIO
from PIL import Image, ImageOps, UnidentifiedImageError

import hashlib
import secrets
import hmac

from model import Cliente, Categoria, Produto
from model import Venda, VendaItem

from dao import ClienteDAO, CategoriaDAO, ProdutoDAO
from dao import VendaDAO

from model import Entregador
from dao import EntregadorDAO

from datetime import datetime
import math


class Service:

    __carrinhos = {}

    @staticmethod
    def senha_gerar_hash(senha):
        salt = secrets.token_hex(16)

        hash_senha = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(salt),
            600000
        ).hex()

        return salt + ":" + hash_senha

    @staticmethod
    def senha_verificar(senha, senha_armazenada):

        if not isinstance(senha, str):
            return False

        if not isinstance(senha_armazenada, str):
            return False

        if not senha_armazenada:
            return False

        try:

            salt, hash_original = senha_armazenada.split(":")

            if len(salt) != 32:
                return False

            if len(hash_original) != 64:
                return False

            salt_bytes = bytes.fromhex(salt)

            hash_senha = hashlib.pbkdf2_hmac(
                "sha256",
                senha.encode("utf-8"),
                salt_bytes,
                600000
            ).hex()

            return hmac.compare_digest(
                hash_senha, hash_original
            )

        except (ValueError, TypeError):
            return False
    @staticmethod
    def cliente_inserir(nome, email, fone, senha=""):
        email = email.strip().lower()

        if not senha.strip():
            raise ValueError("A senha não pode ser vazia!")

        for cliente in ClienteDAO.listar():
            if cliente.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        for entregador in EntregadorDAO.listar():
            if entregador.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        senha_hash = Service.senha_gerar_hash(senha)

        cliente = Cliente(
            0, nome, email, fone, senha_hash
        )

        ClienteDAO.inserir(cliente)


    @staticmethod
    def cliente_listar():
        return ClienteDAO.listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.listar_id(id)


    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        cliente = ClienteDAO.listar_id(id)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        email = email.strip().lower()

        if email == "admin" or cliente.email == "admin":
            if email != cliente.email:
                raise ValueError(
                    "Não é permitido alterar o perfil admin!"
                )

        for c in ClienteDAO.listar():
            if c.id != id and c.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        for entregador in EntregadorDAO.listar():
            if entregador.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        cliente_atualizado = Cliente(
            id, nome, email, fone, cliente.senha
        )

        ClienteDAO.atualizar(cliente_atualizado)


    @staticmethod
    def cliente_excluir(id):
        cliente = ClienteDAO.listar_id(id)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        if cliente.email.strip().lower() == "admin":
            raise ValueError(
                "Não é permitido excluir o administrador!"
            )

        if Service.cliente_possui_carrinho(id):
            raise ValueError(
                "Não é permitido excluir um cliente "
                "que possui produtos no carrinho!"
            )

        for venda in VendaDAO.listar():
            if venda.idCliente == id:
                raise ValueError(
                    "Não é permitido excluir um cliente "
                    "que possui compras realizadas!"
                )

        ClienteDAO.excluir(id)

        Service.__carrinhos.pop(id, None)

    @staticmethod
    def cliente_autenticar(email, senha):
        email = email.strip().lower()

        if not senha:
            return None

        for cliente in ClienteDAO.listar():
            if cliente.email.strip().lower() == email:
                if Service.senha_verificar(
                    senha, cliente.senha
                ):
                    return cliente

        return None

    @staticmethod
    def cliente_abrir_conta(nome, email, fone, senha):
        email = email.strip().lower()

        if email == "admin":
            raise ValueError("E-mail reservado!")

        if not nome.strip() or not email or not fone.strip():
            raise ValueError("Preencha todos os campos!")

        if len(senha) < 6:
            raise ValueError(
                "A senha deve possuir pelo menos 6 caracteres!"
            )

        Service.cliente_inserir(nome, email, fone, senha)

    @staticmethod
    def entregador_inserir(nome, email, fone, senha):
        email = email.strip().lower()

        if email == "admin":
            raise ValueError("E-mail reservado!")

        if not nome.strip() or not email or not fone.strip():
            raise ValueError("Preencha todos os campos!")

        if len(senha) < 6:
            raise ValueError(
                "A senha deve possuir pelo menos 6 caracteres!"
            )

        for cliente in ClienteDAO.listar():
            if cliente.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        for entregador in EntregadorDAO.listar():
            if entregador.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        senha_hash = Service.senha_gerar_hash(senha)

        entregador = Entregador(
            0, nome, email, fone, senha_hash
        )

        EntregadorDAO.inserir(entregador)

    @staticmethod
    def entregador_listar():
        return EntregadorDAO.listar()

    @staticmethod
    def entregador_listar_id(id):
        return EntregadorDAO.listar_id(id)

    @staticmethod
    def entregador_atualizar(id, nome, email, fone):
        entregador = EntregadorDAO.listar_id(id)

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        email = email.strip().lower()

        if not nome.strip() or not email or not fone.strip():
            raise ValueError("Preencha todos os campos!")

        if email == "admin":
            raise ValueError("E-mail reservado!")

        for cliente in ClienteDAO.listar():
            if cliente.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        for e in EntregadorDAO.listar():
            if e.id != id and e.email.strip().lower() == email:
                raise ValueError("E-mail já cadastrado!")

        entregador_atualizado = Entregador(
            id,
            nome,
            email,
            fone,
            entregador.senha
        )

        EntregadorDAO.atualizar(entregador_atualizado)

    @staticmethod
    def entregador_excluir(id):
        entregador = EntregadorDAO.listar_id(id)

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        for venda in VendaDAO.listar():
            if venda.idEntregador == id:
                raise ValueError(
                    "Não é possível excluir um entregador "
                    "vinculado a pedidos!"
                )

        EntregadorDAO.excluir(id)

    @staticmethod
    def entregador_autenticar(email, senha):
        email = email.strip().lower()

        if not senha:
            return None

        for entregador in EntregadorDAO.listar():
            if entregador.email.strip().lower() == email:
                if Service.senha_verificar(
                    senha, entregador.senha
                ):
                    return entregador

        return None

    @staticmethod
    def entregador_abrir_conta(nome, email, fone, senha):
        Service.entregador_inserir(
            nome, email, fone, senha
        )


    @staticmethod
    def categoria_inserir(descricao):
        categoria = Categoria(0, descricao)

        for c in CategoriaDAO.listar():
            if c.descricao.strip().lower() == categoria.descricao.lower():
                raise ValueError("Categoria já cadastrada!")

        CategoriaDAO.inserir(categoria)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)


    @staticmethod
    def categoria_atualizar(id, descricao):
        categoria = CategoriaDAO.listar_id(id)

        if categoria is None:
            raise ValueError("Categoria não encontrada!")

        categoria_atualizada = Categoria(id, descricao)

        for c in CategoriaDAO.listar():
            if c.id != id and c.descricao.strip().lower() == categoria_atualizada.descricao.lower():
                raise ValueError("Categoria já cadastrada!")

        CategoriaDAO.atualizar(categoria_atualizada)


    @staticmethod
    def categoria_excluir(id):
        categoria = CategoriaDAO.listar_id(id)

        if categoria is None:
            raise ValueError("Categoria não encontrada!")

        for produto in ProdutoDAO.listar():
            if produto.idCategoria == id:
                raise ValueError(
                    "Não é permitido excluir uma categoria "
                    "que possui produtos cadastrados!"
                )

        CategoriaDAO.excluir(id)

    @staticmethod
    def produto_salvar_imagem(conteudo):
        if not conteudo:
            raise ValueError("Selecione uma imagem!")

        if len(conteudo) > 5 * 1024 * 1024:
            raise ValueError(
                "A imagem deve ter no máximo 5 MB!"
            )

        try:
            with Image.open(BytesIO(conteudo)) as imagem:
                if imagem.format not in ("JPEG", "PNG", "WEBP"):
                    raise ValueError(
                        "Utilize imagens JPG, PNG ou WEBP!"
                    )

                if imagem.width * imagem.height > 25000000:
                    raise ValueError(
                        "As dimensões da imagem são muito grandes!"
                    )

                imagem = ImageOps.exif_transpose(imagem)
                imagem = imagem.convert("RGBA")

                imagem.thumbnail(
                    (1600, 1600),
                    Image.Resampling.LANCZOS
                )

                raiz = Path(__file__).resolve().parent.parent

                pasta = raiz / "assets" / "produtos"
                pasta.mkdir(parents=True, exist_ok=True)

                nome = f"{uuid4().hex}.png"

                caminho = pasta / nome

                imagem.save(
                    caminho,
                    format="PNG",
                    optimize=True
                )

                return caminho.relative_to(raiz).as_posix()

        except (
            UnidentifiedImageError,
            Image.DecompressionBombError,
            OSError
        ) as erro:
            raise ValueError(
                "Não foi possível processar ou salvar a imagem!"
            ) from erro
    @staticmethod
    def produto_caminho_imagem(imagem):
        if not imagem:
            return None

        raiz = Path(__file__).resolve().parent.parent

        pasta = (raiz / "assets" / "produtos").resolve()
        caminho = (raiz / imagem).resolve()

        if not caminho.is_relative_to(pasta):
            return None

        if caminho.is_file():
            return str(caminho)

        return None


    @staticmethod
    def produto_inserir(descricao, preco, estoque,
                        idCategoria, imagem=None):

        produto = Produto(
            0, descricao, preco, estoque, idCategoria
        )

        if CategoriaDAO.listar_id(idCategoria) is None:
            raise ValueError("Categoria não encontrada!")

        for p in ProdutoDAO.listar():
            if p.descricao.strip().lower() == produto.descricao.lower():
                raise ValueError("Produto já cadastrado!")

        if imagem is not None:
            produto.imagem = Service.produto_salvar_imagem(
                imagem
            )

        ProdutoDAO.inserir(produto)

    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)


    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque,
                          idCategoria, imagem=None):

        produto = ProdutoDAO.listar_id(id)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        produto_atualizado = Produto(
            id,
            descricao,
            preco,
            estoque,
            idCategoria,
            produto.imagem
        )

        if CategoriaDAO.listar_id(idCategoria) is None:
            raise ValueError("Categoria não encontrada!")

        for p in ProdutoDAO.listar():
            if (
                p.id != id
                and p.descricao.strip().lower()
                == produto_atualizado.descricao.lower()
            ):
                raise ValueError("Produto já cadastrado!")

        if imagem is not None:
            produto_atualizado.imagem = (
                Service.produto_salvar_imagem(imagem)
            )

        ProdutoDAO.atualizar(produto_atualizado)

    @staticmethod
    def produto_excluir(id):
        produto = ProdutoDAO.listar_id(id)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        for carrinho in Service.__carrinhos.values():
            if id in carrinho:
                raise ValueError(
                    "Não é permitido excluir um produto "
                    "que está no carrinho de um cliente!"
                )

        for venda in VendaDAO.listar():
            for item in venda.itens:
                if item.idProduto == id:
                    raise ValueError(
                        "Não é permitido excluir um produto "
                        "que já foi vendido!"
                    )

        ProdutoDAO.excluir(id)


    @staticmethod
    def produto_reajustar(percentual):

        if type(percentual) not in (int, float):
            raise ValueError(
                "O percentual de reajuste deve ser numérico!"
            )

        if not math.isfinite(percentual):
            raise ValueError(
                "O percentual de reajuste deve ser um valor finito!"
            )

        if percentual == 0:
            raise ValueError(
                "O percentual de reajuste não pode ser zero!"
            )

        if percentual < -100:
            raise ValueError(
                "O percentual de reajuste não pode ser inferior a -100%!"
            )

        produtos = ProdutoDAO.listar()

        for produto in produtos:
            produto.preco = round(
                produto.preco * (1 + percentual / 100), 2
            )
            ProdutoDAO.atualizar(produto)


    @staticmethod
    def carrinho_obter(id_cliente):
        cliente = ClienteDAO.listar_id(id_cliente)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        if cliente.email == "admin":
            raise ValueError("Operação não permitida!")

        if id_cliente not in Service.__carrinhos:
            Service.__carrinhos[id_cliente] = {}

        return Service.__carrinhos[id_cliente]

    @staticmethod
    def carrinho_esvaziar(id_cliente):
        carrinho = Service.__carrinhos.get(id_cliente)

        if carrinho is not None:
            carrinho.clear()

    @staticmethod
    def cliente_possui_carrinho(id_cliente):
        return bool(
            Service.__carrinhos.get(id_cliente)
        )


    @staticmethod
    def carrinho_inserir(carrinho, id_produto, quantidade):

        produto = ProdutoDAO.listar_id(id_produto)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        if type(quantidade) is not int:
            raise ValueError(
                "A quantidade deve ser um número inteiro!"
            )

        if quantidade <= 0:
            raise ValueError("Quantidade inválida!")

        quantidade_atual = carrinho.get(id_produto, 0)
        quantidade_total = quantidade_atual + quantidade

        if quantidade_total > produto.estoque:
            raise ValueError("Estoque insuficiente!")

        carrinho[id_produto] = quantidade_total

    @staticmethod
    def carrinho_listar(carrinho):
        itens = []

        for id_produto, quantidade in carrinho.items():
            produto = ProdutoDAO.listar_id(id_produto)

            if produto is not None:
                itens.append({
                    "Produto": produto.descricao,
                    "Quantidade": quantidade,
                    "Preço": produto.preco,
                    "Subtotal": round(
                        produto.preco * quantidade, 2
                    )
                })

        return itens

    @staticmethod
    def carrinho_total(carrinho):
        itens = Service.carrinho_listar(carrinho)

        return round(
            sum(item["Subtotal"] for item in itens), 2
        )

    @staticmethod
    def carrinho_comprar(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio!")

        cliente = ClienteDAO.listar_id(id_cliente)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        if cliente.email == "admin":
            raise ValueError("Operação não permitida!")

        itens = []
        produtos = ProdutoDAO.listar()

        for id_produto, quantidade in carrinho.items():
            produto = next(
                (p for p in produtos if p.id == id_produto),
                None
            )

            if produto is None:
                raise ValueError("Produto não encontrado!")

            if type(quantidade) is not int:
                raise ValueError(
                    "A quantidade deve ser um número inteiro!"
                )
            if quantidade <= 0:
                raise ValueError("Quantidade inválida!")

            if quantidade > produto.estoque:
                raise ValueError(
                    f"Estoque insuficiente: {produto.descricao}"
                )

            item = VendaItem(
                produto.id,
                produto.descricao,
                quantidade,
                produto.preco
            )

            itens.append(item)

        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        venda = Venda(
            0, id_cliente, data, itens
        )

        for produto in produtos:
            if produto.id in carrinho:
                produto.estoque -= carrinho[produto.id]

        ProdutoDAO.salvar(produtos)
        VendaDAO.inserir(venda)

        carrinho.clear()

        return venda

    @staticmethod
    def venda_listar_cliente(id_cliente):
        return [
            venda for venda in VendaDAO.listar()
            if venda.idCliente == id_cliente
        ]

    @staticmethod
    def venda_listar():
        return VendaDAO.listar()

    @staticmethod
    def venda_listar_id(id):
        return VendaDAO.listar_id(id)

    @staticmethod
    def venda_listar_pendentes():
        return [
            venda for venda in VendaDAO.listar()
            if venda.situacao == Venda.PEDIDO_REALIZADO
        ]

    @staticmethod
    def venda_distribuir(id_venda, id_entregador):
        venda = VendaDAO.listar_id(id_venda)

        if venda is None:
            raise ValueError("Venda não encontrada!")

        entregador = EntregadorDAO.listar_id(
            id_entregador
        )

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        if venda.situacao != Venda.PEDIDO_REALIZADO:
            raise ValueError(
                "Este pedido já foi distribuído ou entregue!"
            )

        venda.idEntregador = entregador.id
        venda.situacao = Venda.PEDIDO_ENVIADO

        VendaDAO.atualizar(venda)

    @staticmethod
    def venda_listar_entregador(id_entregador):
        entregador = EntregadorDAO.listar_id(
            id_entregador
        )

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        return [
            venda for venda in VendaDAO.listar()
            if venda.idEntregador == id_entregador
        ]

    @staticmethod
    def venda_confirmar_entrega(id_venda, id_entregador):
        entregador = EntregadorDAO.listar_id(
            id_entregador
        )

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        venda = VendaDAO.listar_id(id_venda)

        if venda is None:
            raise ValueError("Venda não encontrada!")

        if venda.idEntregador != id_entregador:
            raise ValueError(
                "Este pedido não pertence ao entregador!"
            )

        if venda.situacao != Venda.PEDIDO_ENVIADO:
            raise ValueError(
                "Este pedido não está aguardando entrega!"
            )

        venda.situacao = Venda.PEDIDO_ENTREGUE

        VendaDAO.atualizar(venda)
        

    @staticmethod
    def venda_dashboard():

        vendas = VendaDAO.listar()

        faturamento = 0
        unidades_vendidas = 0

        situacoes = {
            Venda.PEDIDO_REALIZADO: 0,
            Venda.PEDIDO_ENVIADO: 0,
            Venda.PEDIDO_ENTREGUE: 0
        }

        produtos_vendidos = {}
        faturamento_diario = {}

        for venda in vendas:

            faturamento += venda.total

            situacoes[venda.situacao] += 1

            data = str(venda.data).split()[0]

            if data not in faturamento_diario:
                faturamento_diario[data] = 0

            faturamento_diario[data] += venda.total

            for item in venda.itens:

                unidades_vendidas += item.quantidade

                if item.idProduto not in produtos_vendidos:

                    produtos_vendidos[item.idProduto] = {
                        "id": item.idProduto,
                        "descricao": item.descricao,
                        "quantidade": 0,
                        "faturamento": 0
                    }

                produtos_vendidos[item.idProduto][
                    "quantidade"
                ] += item.quantidade

                produtos_vendidos[item.idProduto][
                    "faturamento"
                ] += item.subtotal

        total_vendas = len(vendas)

        ticket_medio = (
            faturamento / total_vendas
            if total_vendas > 0
            else 0
        )

        ranking_produtos = sorted(
            produtos_vendidos.values(),
            key=lambda produto: produto["quantidade"],
            reverse=True
        )

        for produto in ranking_produtos:
            produto["faturamento"] = round(
                produto["faturamento"], 2
            )

        return {
            "faturamento": round(faturamento, 2),
            "total_vendas": total_vendas,
            "unidades_vendidas": unidades_vendidas,
            "ticket_medio": round(ticket_medio, 2),
            "situacoes": situacoes,
            "produtos_vendidos": ranking_produtos,
            "faturamento_diario": {
                data: round(valor, 2)
                for data, valor in faturamento_diario.items()
            }
        }