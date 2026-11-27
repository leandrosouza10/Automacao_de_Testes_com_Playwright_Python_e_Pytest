from pages.base_page import BasePage

class Cadastro_novo_usuario(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.input_nome = page.get_by_role("textbox", name="Name")
        self.input_email = page.locator("form").filter(has_text="Signup").get_by_placeholder("Email Address")
        self.botao_cadastrar = page.get_by_role("button", name="Signup")  
        self.input_senha = page.get_by_role("textbox", name="Password *")      
        self.input_primeiro_nome = page.get_by_role("textbox", name="First name *")
        self.input_segundo_nome = page.get_by_role("textbox", name="Last name *")
        self.input_endereco = page.get_by_role("textbox", name="Address * (Street address, P.")
        self.input_estado = page.get_by_role("textbox", name="State *")
        self.input_cidade = page.get_by_role("textbox", name="City * Zipcode *")
        self.input_cep = page.locator("#zipcode")
        self.input_num_celular = page.get_by_role("textbox", name="Mobile Number *")
        self.botao_criar_conta = page.get_by_role("button", name="Create Account")

    def cadastrar_usuario(self, nome="", email=""):
        self.input_nome.fill(nome)
        self.input_email.fill(email)
        self.botao_cadastrar.click()

    def dados_usuario(self, senha, primeiroNome="", segundoNome="", endereco="", 
                      estado="", cidade="", cep="", celular=""):
        self.input_senha.fill(senha)
        self.input_primeiro_nome.fill(primeiroNome)
        self.input_segundo_nome.fill(segundoNome)
        self.input_endereco.fill(endereco)
        self.input_estado.fill(estado)
        self.input_cidade.fill(cidade)
        self.input_cep.fill(cep)
        self.input_num_celular.fill(celular)        
        self.botao_criar_conta.click()


