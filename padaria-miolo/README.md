# Padaria Miolo

Aplicação acadêmica em Django para consultar o cardápio e registrar pedidos de entrega ou retirada. O catálogo de demonstração contém produtos fictícios. A equipe da padaria pode consultar os pedidos registrados pelo painel administrativo.

## Rodar no Windows

No terminal, dentro da pasta do projeto, com Python 3.10 ou posterior instalado:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata cardapio
.\.venv\Scripts\python.exe manage.py runserver
```

Abra http://127.0.0.1:8000/. Em macOS ou Linux, use `python3 -m venv .venv` e substitua `.\.venv\Scripts\python.exe` por `.venv/bin/python`.

## Atualizar uma instalação existente

Copie os arquivos atualizados para a pasta do projeto, preservando o arquivo local `db.sqlite3`. Execute `manage.py migrate` com o mesmo Python do ambiente virtual. A migração atualiza o produto de demonstração do cardápio, enquanto os pedidos anteriores mantêm os nomes e preços originais.

## Acessar o painel

Crie um usuário com `manage.py createsuperuser`, usando o Python do ambiente virtual, e acesse http://127.0.0.1:8000/admin/. Cadastre os produtos e consulte ou atualize os pedidos em **Loja**.

## Publicar o código

Crie um repositório vazio no GitHub. Dentro da pasta do projeto:

```sh
git init
git add .
git commit -m "Cria site da Padaria Miolo"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/padaria-miolo.git
git push -u origin main
```

Troque o endereço pelo do seu repositório. Entregue esse link com o relatório. Se optar por repositório privado, conceda acesso aos docentes. O servidor do Django é usado localmente para demonstração. O projeto registra o pedido no SQLite, sem pagamento online ou integração com entregadores.

## Créditos

Foto de capa de [tommao wang no Unsplash](https://unsplash.com/photos/assortment-of-artisanal-sourdough-breads-in-a-bakery-display-8tIB5BBc6fc).

Fontes [Libre Baskerville](https://fontsource.org/fonts/libre-baskerville/about) e [Open Sans](https://fontsource.org/fonts/open-sans/about), sob a SIL Open Font License. Os arquivos de licença acompanham as fontes locais.
