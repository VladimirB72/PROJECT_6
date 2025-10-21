import pytest
from playwright.sync_api import sync_playwright, Page, TimeoutError

@pytest.fixture()
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        yield browser
        browser.close()

@pytest.fixture()
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def refuse_cookies(page: Page):
    """Odmítne cookies, pokud se zobrazí tlačítko odmítnutí."""
    try:
        btn_refuse = page.locator("#cookiescript_reject")
        if btn_refuse.wait_for(state="visible", timeout=5000):
            btn_refuse.click()
            print("Cookies byly odmítnuty.")
    except TimeoutError:
        print("Žádné tlačítko pro odmítnutí cookies se nezobrazilo.")
    except Exception as e:
        print(f"Chyba při odmítání cookies: {e}")

def test_open_homepage(page: Page):
    """Ověří, že se domovská stránka Mironetu načte a obsahuje logo."""
    page.goto("https://www.mironet.cz/", timeout=60000)
    refuse_cookies(page)
    page.wait_for_load_state("domcontentloaded")
    assert "Mironet" in page.title()

def test_navigation_category(page: Page):
    """Otevře kategorii Počítače a notebooky a ověří, že stránka má nadpis."""
    page.goto("https://www.mironet.cz/pocitace-a-notebooky+rzn10761/", timeout=60000)
    refuse_cookies(page)
    page.wait_for_load_state("domcontentloaded")
    heading = page.locator("h1")
    assert heading.is_visible()
    assert "počítače" in heading.inner_text().lower() or "notebooky" in heading.inner_text().lower()

def test_contact_page(page: Page):
    """Ověří, že stránka Kontakt se načte a obsahuje kontaktní informace."""
    page.goto("https://www.mironet.cz/kontakty+dp1.htm", timeout=60000)
    refuse_cookies(page)
    page.wait_for_load_state("domcontentloaded")
    html = page.content().lower()
    assert "kontakt" in page.title().lower() or "kontakty" in html
    elements = page.locator("text=Mironet.cz")
    assert elements.count() > 0, "Na stránce se nenašel text 'Mironet.cz'."
    assert elements.first.is_visible(), "Text 'Mironet.cz' není viditelný."
