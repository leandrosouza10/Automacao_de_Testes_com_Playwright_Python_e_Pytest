from playwright.sync_api  import expect


def test_importar_arquivo_unico (page):
    page.goto("https://www.transfernow.net/pt")   
    page.get_by_role("button", name="Recusar").click()     
    with page.expect_file_chooser() as fc_info:
        page.get_by_role("button", name="Começar").click()
    file_chooser = fc_info.value
    file_chooser.set_files(r"stores\test_importar_arquivo\test_123.txt")      
    page.get_by_role("button", name="Criar um link").click() 
    page.get_by_role("textbox", name="Seu e-mail").click()    
    page.get_by_role("textbox", name="Seu e-mail").fill("teste@te.com.br")
    page.get_by_role("button", name="Obter um link · 1 arquivo ·").click()
    expect(page.get_by_text("Seu link está pronto!")).to_be_visible()


def test_importar_arquivo_multiplo (page):
    page.goto("https://www.transfernow.net/pt")   
    page.get_by_role("button", name="Recusar").click()     
    with page.expect_file_chooser() as fc_info:
        page.get_by_role("button", name="Começar").click()
    file_chooser = fc_info.value
    file_chooser.set_files([r"stores\test_importar_arquivo\test_123.txt",
                            r"stores\test_importar_arquivo\test_124.txt",
                            r"stores\test_importar_arquivo\test_125.txt"])      
    page.get_by_role("button", name="Criar um link").click() 
    page.get_by_role("textbox", name="Seu e-mail").click()    
    page.get_by_role("textbox", name="Seu e-mail").fill("teste@te.com.br")
    page.get_by_role("button", name="Obter um link · 3 arquivos ·").click()
    expect(page.get_by_text("Seu link está pronto!")).to_be_visible()
    


    