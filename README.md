# 💰 API REST de Controle Financeiro Pessoal

API REST completa para controle financeiro pessoal desenvolvida com **Python** e **FastAPI**. Sistema com autenticação JWT, CRUD de usuários, transações, categorias e relatórios mensais.

## 🚀 Funcionalidades

- ✅ **CRUD de Usuários** - Criação e gerenciamento de usuários
- ✅ **CRUD de Transações** - Registro de receitas e despesas
- ✅ **CRUD de Categorias** - Organização por categorias (alimentação, aluguel, etc.)
- ✅ **Resumo Mensal** - Total gasto, receitas e saldo por mês
- ✅ **Autenticação JWT** - Sistema seguro de autenticação
- ✅ **Docker** - Containerização completa com PostgreSQL

## 📋 Tecnologias

- **Python 3.11+**
- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para banco de dados
- **Pydantic** - Validação de dados
- **JWT** - Autenticação com tokens
- **PostgreSQL** / **SQLite** - Banco de dados
- **Docker** - Containerização

## 🛠️ Instalação

### Opção 1: Docker (Recomendado)

1. Clone o repositório:
```bash
git clone <repo-url>
cd controle_financeiro
```

2. Execute com Docker Compose:
```bash
docker-compose up --build
```

A API estará disponível em `http://localhost:8000`

### Opção 2: Instalação Local

1. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute a aplicação:
```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`

## 📚 Documentação da API

Após iniciar o servidor, acesse:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔐 Autenticação

A API utiliza autenticação JWT. Para usar os endpoints protegidos:

1. **Criar usuário** (POST `/users/`)
2. **Fazer login** (POST `/auth/login`) - Retorna um token JWT
3. **Usar o token** - Adicione no header: `Authorization: Bearer <token>`

### Exemplo de Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=seu_usuario&password=sua_senha"
```

## 📖 Endpoints Principais

### Autenticação
- `POST /auth/login` - Login e obtenção de token JWT

### Usuários
- `POST /users/` - Criar novo usuário
- `GET /users/me` - Obter dados do usuário atual
- `GET /users/{user_id}` - Obter usuário por ID

### Categorias
- `POST /categories/` - Criar categoria
- `GET /categories/` - Listar categorias do usuário
- `GET /categories/{category_id}` - Obter categoria por ID
- `PUT /categories/{category_id}` - Atualizar categoria
- `DELETE /categories/{category_id}` - Deletar categoria

### Transações
- `POST /transactions/` - Criar transação (receita/despesa)
- `GET /transactions/` - Listar transações (com filtros opcionais)
- `GET /transactions/{transaction_id}` - Obter transação por ID
- `PUT /transactions/{transaction_id}` - Atualizar transação
- `DELETE /transactions/{transaction_id}` - Deletar transação

### Resumo
- `GET /summary/monthly` - Resumo mensal (pode filtrar por ano/mês)
- `GET /summary/current-month` - Resumo do mês atual

## 📝 Exemplos de Uso

### Criar uma Transação

```bash
curl -X POST "http://localhost:8000/transactions/" \
  -H "Authorization: Bearer <seu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1500.00,
    "type": "income",
    "description": "Salário",
    "category_id": 1
  }'
```

### Obter Resumo do Mês Atual

```bash
curl -X GET "http://localhost:8000/summary/current-month" \
  -H "Authorization: Bearer <seu_token>"
```

## 🗄️ Estrutura do Banco de Dados

- **users** - Usuários do sistema
- **categories** - Categorias de transações (por usuário)
- **transactions** - Transações financeiras (receitas/despesas)

## 🔒 Segurança

- Senhas são hashadas com bcrypt
- Tokens JWT com expiração configurável
- Validação de dados com Pydantic
- Isolamento de dados por usuário

## 🚀 Produção

Para produção, considere:

1. Alterar `SECRET_KEY` no arquivo `.env`
2. Configurar HTTPS
3. Usar PostgreSQL em vez de SQLite
4. Configurar variáveis de ambiente adequadamente
5. Adicionar rate limiting
6. Configurar CORS apropriadamente

## 📄 Licença

Este projeto é de código aberto e está disponível para uso educacional e pessoal.

## 👨‍💻 Autor

Desenvolvido como projeto de portfólio demonstrando:
- APIs REST
- Modelagem de banco de dados
- Boas práticas de desenvolvimento
- Segurança básica
- Organização de projeto
