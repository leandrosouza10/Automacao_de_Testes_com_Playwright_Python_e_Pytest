
class BasePage:
    def __init__(self, page):     
        self.page = page   
        self.botao_home = page.get_by_role("link", name=" Home")
        self.botao_Produtos = page.get_by_role("link", name=" Products")
        self.botao_carrinho=  page.get_by_role("link", name=" Cart")
        self.botao_cadastro_login = page.get_by_role("link", name=" Signup / Login")

    def acessar_home(self):
        self.page.goto('https://www.automationexercise.com/')

    def acessar_carrinho(self):
        self.botao_carrinho.click()

    def acessar_cadastro_login(self):
        self.acessar_cadastro_login.click()
        

    




