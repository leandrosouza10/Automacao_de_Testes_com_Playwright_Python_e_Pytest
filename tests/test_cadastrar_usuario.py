from pages.cadastro_novo_usuario import Cadastro_novo_usuario
from playwright.sync_api import expect

def test_novo_usuario(page):
    cadastrar = Cadastro_novo_usuario(page)
    cadastrar.acessar_home()
    cadastrar.acessar_cadastro_login()
    expect(page.get_by_role("heading", name="New User Signup!")).to_contain_text("New User Signup!")    
    cadastrar.cadastrar_usuario(nome="fulado teste", email="1252d@test.com")  
    expect(page.get_by_text("Enter Account Information")).to_contain_text("Enter Account Information")    
    cadastrar.dados_usuario(senha="12345W",primeiroNome="teste1",segundoNome="Dteste",endereco="Rua TESTE",
                            estado="TS",cidade="NovaTs",cep="12545665",celular="12345678", )
    expect(page.get_by_text("Address Information")).to_contain_text("Address Information")
    page.pause()
    


