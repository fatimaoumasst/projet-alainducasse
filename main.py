from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from fake_useragent import UserAgent
import time
import csv

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option('prefs', {'profile.managed_default_content_settings.media_stream': 2})
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument('--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies')
options.add_argument('--autoplay-policy=user-required')

ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.lechocolat-alainducasse.com/fr/')
print('Page ouverte')

# Cookies
try:
    monbouton = WebDriverWait(monpilote, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accepter')]"))
    )
    time.sleep(1)
    monbouton.click()
    print('cookie')
except:
    print('pas de cookie')

# Aller sur la page de recherche tablette
monpilote.get('https://www.lechocolat-alainducasse.com/fr/recherche?controller=search&s=tablette')
print('recherche lancée')
time.sleep(3)

# Liste globale — un bloc par produit
listGlobale = WebDriverWait(monpilote, 10).until(
    EC.presence_of_all_elements_located((
        By.XPATH, '//*[@id="js-product-list"]//div[contains(@class,"productMiniature")]'
    ))
)

a = []
a.append(['Produit', 'Prix'])

for x in listGlobale:
    try:
        info1 = x.find_element(By.XPATH, './/a[contains(@class,"productMiniature__name")]').text
    except:
        info1 = 'abs'

    try:
        info2 = x.find_element(By.XPATH, './/span[contains(@class,"price")]').text
    except:
        info2 = 'abs'

    r = [info1, info2]

    if info1 != '' and info1 != 'abs':
        a.append(r)
        print(len(a), r)

print(a)

# Enregistrer en CSV
fichier = open("ducasse_chocolat.csv", "w", newline="", encoding="utf-8")
ecrivain = csv.writer(fichier, delimiter=',')
ecrivain.writerows(a)
fichier.close()

print('Fichier enregistré')
input("Presser entrée pour quitter...")