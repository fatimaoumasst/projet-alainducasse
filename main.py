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

# Aller directement sur la fiche de la tablette Assemblage
monpilote.get('https://www.lechocolat-alainducasse.com/fr/tablette-signature-assemblage-75')
print('page tablette assemblage ouverte')
time.sleep(4)

# descendre un peu pour voir le prix
monpilote.execute_script("window.scrollTo(0, 500)")
time.sleep(1)

# récupérer le nom
nom = WebDriverWait(monpilote, 10).until(
    EC.presence_of_element_located((By.XPATH, "//h1"))
).text

# récupérer le prix
prix = WebDriverWait(monpilote, 10).until(
    EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'€')]"))
).text

print("Produit :", nom)
print("Prix :", prix)

# mettre dans le panier
try:
    bouton_panier = WebDriverWait(monpilote, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Ajouter au panier')]"))
    )
    bouton_panier.click()
    print("Produit ajouté au panier")
    time.sleep(2)
except:
    print("Bouton panier non trouvé")

# CSV
a = []
a.append(["Produit", "Prix"])
a.append([nom, prix])

fichier = open("ducasse_tablette_assemblage.csv", "w", newline="", encoding="utf-8")
ecrivain = csv.writer(fichier, delimiter=",")
ecrivain.writerows(a)
fichier.close()

print("Fichier enregistré")
input("Presser entrée pour quitter...")