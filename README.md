# Playwright testy pro Mironet.cz

    automatizované testy webu "https://www.mironet.cz" vytvořené pomocí Playwright a pytest.

## Obsah testů

- **Odmítnutí cookies**: Funkce automaticky kliká na tlačítko „Odmítnout cookies“, pokud je viditelné.
- **Test domovské stránky**: Ověřuje, že se stránka Mironet.cz načte a obsahuje logo.
- **Test kategorie počítačů/notebooků**: Ověřuje načtení příslušné kategorie a zobrazení nadpisu.
- **Test kontaktní stránky**: Ověřuje načtení kontaktní stránky a zobrazení informací „Mironet.cz“.

## Jak spustit testy

 **Instalace závislostí**  
    Nejprve nainstalujte Playwright a pytest (ideálně v Python virtuálním prostředí):

`pip install playwright pytest`
`playwright install`

**Spuštění testů**  
Spusťte všechny testy ve skriptu:

`pytest mironet.py`
