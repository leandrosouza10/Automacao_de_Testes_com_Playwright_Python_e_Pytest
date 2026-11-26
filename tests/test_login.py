from pages.cadastro_login import Cadastro_login
from playwright.sync_api import expect

def test_login_valido(page):
    login = Cadastro_login(page)
    login.acessar_home()
    login.acessar_cadastro_login()
    login.fazer_login(email="teste@testeabcde.com", senha="123456789")
    expect(page.get_by_role("link", name="Logout")).to_be_visible()
    #page.pause()

def test_nao_logado(page):
    login = Cadastro_login(page)
    login.acessar_home()
    expect(page.get_by_role("link", name="Logout")).not_to_be_visible()

    
