"""
Script de testes para a API de Controle Financeiro
"""
import requests
import json
import time
import sys
from typing import Optional

# Configura encoding para UTF-8 no Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

BASE_URL = "http://localhost:8000"

# Cores para output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_test(name: str):
    print(f"\n{Colors.BLUE}🧪 Testando: {name}{Colors.END}")

def print_success(message: str):
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")

def print_error(message: str):
    print(f"{Colors.RED}❌ {message}{Colors.END}")

def print_info(message: str):
    print(f"{Colors.YELLOW}ℹ️  {message}{Colors.END}")

def test_root():
    """Testa endpoint raiz"""
    print_test("GET /")
    try:
        response = requests.get(f"{BASE_URL}/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        print_success(f"Root endpoint: {data['message']}")
        return True
    except Exception as e:
        print_error(f"Erro no root: {e}")
        return False

def test_health():
    """Testa health check"""
    print_test("GET /health")
    try:
        response = requests.get(f"{BASE_URL}/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        print_success("Health check OK")
        return True
    except Exception as e:
        print_error(f"Erro no health check: {e}")
        return False

def test_create_user(username: str, email: str, password: str):
    """Testa criação de usuário"""
    print_test("POST /users/ - Criar usuário")
    try:
        response = requests.post(
            f"{BASE_URL}/users/",
            json={
                "username": username,
                "email": email,
                "password": password
            }
        )
        if response.status_code == 201:
            data = response.json()
            print_success(f"Usuário criado: {data['username']} (ID: {data['id']})")
            return data
        else:
            print_error(f"Erro ao criar usuário: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro na criação de usuário: {e}")
        return None

def test_login(username: str, password: str) -> Optional[str]:
    """Testa login e retorna token"""
    print_test("POST /auth/login - Login")
    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            data={
                "username": username,
                "password": password
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        if response.status_code == 200:
            data = response.json()
            token = data["access_token"]
            print_success(f"Login realizado com sucesso. Token obtido.")
            return token
        else:
            print_error(f"Erro no login: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro no login: {e}")
        return None

def test_get_current_user(token: str):
    """Testa obter usuário atual"""
    print_test("GET /users/me - Usuário atual")
    try:
        response = requests.get(
            f"{BASE_URL}/users/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            print_success(f"Usuário atual: {data['username']} ({data['email']})")
            return data
        else:
            print_error(f"Erro ao obter usuário: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_create_category(token: str, name: str, description: str = None):
    """Testa criação de categoria"""
    print_test(f"POST /categories/ - Criar categoria '{name}'")
    try:
        payload = {"name": name}
        if description:
            payload["description"] = description
        
        response = requests.post(
            f"{BASE_URL}/categories/",
            json=payload,
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 201:
            data = response.json()
            print_success(f"Categoria criada: {data['name']} (ID: {data['id']})")
            return data
        else:
            print_error(f"Erro ao criar categoria: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_list_categories(token: str):
    """Testa listar categorias"""
    print_test("GET /categories/ - Listar categorias")
    try:
        response = requests.get(
            f"{BASE_URL}/categories/",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            print_success(f"Total de categorias: {len(data)}")
            return data
        else:
            print_error(f"Erro: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_create_transaction(token: str, amount: float, type: str, description: str = None, category_id: int = None):
    """Testa criação de transação"""
    print_test(f"POST /transactions/ - Criar transação ({type}): R$ {amount:.2f}")
    try:
        payload = {
            "amount": amount,
            "type": type,
        }
        if description:
            payload["description"] = description
        if category_id:
            payload["category_id"] = category_id
        
        response = requests.post(
            f"{BASE_URL}/transactions/",
            json=payload,
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 201:
            data = response.json()
            print_success(f"Transação criada: {data['type']} de R$ {data['amount']:.2f} (ID: {data['id']})")
            return data
        else:
            print_error(f"Erro ao criar transação: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_list_transactions(token: str):
    """Testa listar transações"""
    print_test("GET /transactions/ - Listar transações")
    try:
        response = requests.get(
            f"{BASE_URL}/transactions/",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            print_success(f"Total de transações: {len(data)}")
            return data
        else:
            print_error(f"Erro: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_monthly_summary(token: str):
    """Testa resumo mensal"""
    print_test("GET /summary/monthly - Resumo mensal")
    try:
        response = requests.get(
            f"{BASE_URL}/summary/monthly",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            print_success(f"Resumos encontrados: {len(data)}")
            for summary in data:
                print_info(f"  {summary['month']:02d}/{summary['year']}: "
                          f"Receitas: R$ {summary['total_income']:.2f}, "
                          f"Despesas: R$ {summary['total_expense']:.2f}, "
                          f"Saldo: R$ {summary['balance']:.2f}")
            return data
        else:
            print_error(f"Erro: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def test_current_month_summary(token: str):
    """Testa resumo do mês atual"""
    print_test("GET /summary/current-month - Resumo mês atual")
    try:
        response = requests.get(
            f"{BASE_URL}/summary/current-month",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            print_success(f"Resumo do mês atual ({data['month']:02d}/{data['year']}):")
            print_info(f"  Receitas: R$ {data['total_income']:.2f}")
            print_info(f"  Despesas: R$ {data['total_expense']:.2f}")
            print_info(f"  Saldo: R$ {data['balance']:.2f}")
            print_info(f"  Total de transações: {data['transaction_count']}")
            return data
        else:
            print_error(f"Erro: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print_error(f"Erro: {e}")
        return None

def main():
    """Executa todos os testes"""
    print(f"\n{Colors.BLUE}{'='*60}")
    print("🚀 INICIANDO TESTES DA API DE CONTROLE FINANCEIRO")
    print(f"{'='*60}{Colors.END}\n")
    
    # Aguarda servidor iniciar
    print_info("Aguardando servidor iniciar...")
    time.sleep(3)
    
    results = {
        "passed": 0,
        "failed": 0
    }
    
    # Testes básicos
    if test_root():
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    if test_health():
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Criar usuário
    user = test_create_user("testuser", "test@example.com", "senha123")
    if user:
        results["passed"] += 1
    else:
        results["failed"] += 1
        print_error("Não é possível continuar sem criar usuário")
        return
    
    # Login
    token = test_login("testuser", "senha123")
    if token:
        results["passed"] += 1
    else:
        results["failed"] += 1
        print_error("Não é possível continuar sem login")
        return
    
    # Obter usuário atual
    if test_get_current_user(token):
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Criar categorias
    cat1 = test_create_category(token, "Alimentação", "Gastos com alimentação")
    if cat1:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    cat2 = test_create_category(token, "Transporte", "Gastos com transporte")
    if cat2:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Listar categorias
    if test_list_categories(token):
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Criar transações
    trans1 = test_create_transaction(token, 5000.00, "income", "Salário", None)
    if trans1:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    trans2 = test_create_transaction(token, 150.50, "expense", "Supermercado", cat1["id"] if cat1 else None)
    if trans2:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    trans3 = test_create_transaction(token, 89.90, "expense", "Uber", cat2["id"] if cat2 else None)
    if trans3:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    trans4 = test_create_transaction(token, 1200.00, "expense", "Aluguel", None)
    if trans4:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Listar transações
    if test_list_transactions(token):
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Resumo mensal
    if test_monthly_summary(token):
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Resumo mês atual
    if test_current_month_summary(token):
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Resumo final
    print(f"\n{Colors.BLUE}{'='*60}")
    print("📊 RESULTADO DOS TESTES")
    print(f"{'='*60}{Colors.END}")
    print(f"{Colors.GREEN}✅ Testes passados: {results['passed']}{Colors.END}")
    print(f"{Colors.RED}❌ Testes falhados: {results['failed']}{Colors.END}")
    total = results["passed"] + results["failed"]
    if total > 0:
        success_rate = (results["passed"] / total) * 100
        print(f"\nTaxa de sucesso: {success_rate:.1f}%")
    print()

if __name__ == "__main__":
    main()
