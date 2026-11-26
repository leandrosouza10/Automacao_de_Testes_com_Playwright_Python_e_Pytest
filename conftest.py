import pytest

@pytest.fixture()
def context(browser): # Cria um novo contexto de navegador para cada teste, garantindo isolamento.  
    contexto = browser.new_context(base_url="https://www.automationexercise.com/")
    yield contexto
    contexto.close()

@pytest.fixture()
def page(context): # Cria uma nova página por teste, com tempo de espera configurado.
    pagina = context.new_page()
    pagina.set_default_timeout(10000)  # timeout padrão para ações
    pagina.set_default_navigation_timeout(30000) # timeout para navegação
    yield pagina
    pagina.close()


