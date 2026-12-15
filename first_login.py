"""Jednorazowa weryfikacja urzadzenia w profilu testowym Chrome."""
from conftest import create_driver

driver = create_driver()
driver.get("https://login.salesforce.com/?login=1")
print("1. Zaloguj sie: username, haslo, kod z maila (zostaw zaznaczone 'Don't ask again').")
print("2. Po wejsciu do Salesforce kliknij avatar -> Log Out.")
input("3. Gdy zobaczysz strone logowania, wcisnij tutaj Enter...")
driver.quit()
print("Profil zapisany. Teraz uruchom: pytest")