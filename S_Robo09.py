from webbrowser import Chrome

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time as t

from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
navegador = webdriver.Chrome(options=chrome_options, service=Service(r"C:\\RPA\\chromedriver.exe"))

navegador.get("https://ferendum.com/pt/")
navegador.maximize_window()
t.sleep(3)
navegador.find_element(By.NAME, "titulo").send_keys("Curso Rpa com PY! (Marcos Burini05)")
navegador.find_element(By.NAME, "descripcion").send_keys("Os robôs eatão cada vez mais frequentes em nossas vidas.")
navegador.find_element(By.NAME, "creador").send_keys("Marcos Curso RPA com Python")
navegador.find_element(By.CSS_SELECTOR, 'input[type="email"]').send_keys("ktchuganada@gmail.com")
navegador.find_element(By.ID, "op1").send_keys("Sim! Ela me ajudou muito...")
navegador.find_element(By.ID, "op2").send_keys("Não! Estou com medo de perder o emprego...")
navegador.find_element(By.NAME, "config_anonimo").click()
navegador.find_element(By.NAME, "config_priv_pub").click()
navegador.find_element(By.NAME, "config_un_solo_voto").click()
navegador.find_element(By.NAME, "accept_terms_checkbox").click()
t.sleep(1)
navegador.find_element(By.CSS_SELECTOR, 'input[value="Criar enquete"]').click()
navegador.find_element(By.ID, "crear_votacion").click()
t.sleep(3)
texto = navegador.find_element(By.ID, "textoACopiar").text
print(texto)
navegador.quit()


