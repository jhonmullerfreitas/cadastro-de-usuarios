# cadastro-de-usuarios
Essa é uma API para cadastro de usuários, desenvolvida com Python + Django + DjangoRestFramework

## Função da API
Essa API foi criada para realizar o cadastro de usuários com os seguintes dados: nome, cpf, data de nascimento, email.

## Principais libs, ferramentas e linguagem 
- Django - Framework web Python de alto nível que incentiva o desenvolvimento rápido e um design limpo e pragmático
- Djangorestframework - é um conjunto de ferramentas poderoso e flexível para a criação de APIs Web
- Python - linguagem de programação que permite trabalhar rapidamente e integrar sistemas de forma mais eficaz
- Pip - gerenciador de pacotes do Python
- Git - ferramenta para versionamento de código
- Insomnia - é um aplicativo de desktop de código aberto que simplifica o design, a depuração e o teste de APIs

## Requisitos para rodar este projeto em sua máquina
- Para utilizar este projeto em sua máquina é necessário ter o Python instalado, a ferramenta de versionamento Git (recomendado),
um editor de código como o Visual Studio Code (recomendado)
- Você pode utilizar um cliente para requisições como o Insomnia, Postman ou algum de sua preferência.

## Clonando o projeto
- Para clonar este projeto execute o seguinte comando no seu terminal: `$ git clone https://github.com/jhonmullerfreitas/cadastro-de-usuarios.git`

## Configurando o projeto:
- Após clonar o projeto, entre dentro do diretório clonado com o comando: `$ cd cadastro-de-usuario`
- Agora crie o diretório de ambiente virtual "venv" com o comando: `$ python -m venv venv`
- Agora vamos acessar o nosso ambiente virtual: `$ .\venv\Script\activate`
- Instale as dependências do projeto: `$ pip install -r requirements.txt`
- Estamos prontos para executar o projeto: `$ python manage.py runserver`
- O projeto executará em localhost com a url base: `http://127.0.0.1:8000/`

## Rotas:
- Criar um usuário: `http://127.0.0.1:8000/api/usuarios/`
- Buscar todos os usuários: `http://127.0.0.1:8000/api/usuarios/`
- Buscar usuário por email: `http://127.0.0.1:8000/api/usuarios/usuario@gmail.com/`
- Atualizar usuário por id (exemplo: id=7): `http://127.0.0.1:8000/api/usuarios/7/`
- Deletar usuário usando o email: `http://127.0.0.1:8000/api/usuarios/usuario@gmail.com/`
- Deletar usuário usando o id: `http://127.0.0.1:8000/api/usuarios/7/`


