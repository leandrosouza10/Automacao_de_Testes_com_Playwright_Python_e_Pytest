
def test_get_by_role(page):
    page.goto('https://www.automationexercise.com/')
    page.pause()
    page.get_by_role("link", name="Signup / Login").click()

