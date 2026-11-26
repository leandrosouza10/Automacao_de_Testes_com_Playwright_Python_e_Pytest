from pages.cadastro_novo_usuario import Cadastro_novo_usuario
from playwright.sync_api import expect

def test_novo_usuario(page):
    cadastrar = Cadastro_novo_usuario(page)
    cadastrar.acessar_home()
    cadastrar.acessar_cadastro_login()
    cadastrar.cadastrar_usuario(nome="fulado teste", email="125c@test.com")
    expect(page.get_by_text("Enter Account Information")).to_be_visible()
    


