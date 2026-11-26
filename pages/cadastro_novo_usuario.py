from pages.base_page import BasePage

class Cadastro_novo_usuario(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.input_nome = page.get_by_role("textbox", name="Name")
        self.input_email = page.locator("form").filter(has_text="Signup").get_by_placeholder("Email Address")
        self.botao_cadastrar = page.get_by_role("button", name="Signup")

    def cadastrar_usuario(self, nome="", email=""):
        self.input_nome.fill(nome)
        self.input_email.fill(email)
        self.botao_cadastrar.click()


