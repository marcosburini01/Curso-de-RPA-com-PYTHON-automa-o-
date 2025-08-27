from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
import time as t

from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
navegador = webdriver.Chrome(options=chrome_options, service=Service(r"C:\\RPA\\chromedriver.exe"))

navegador.get("https://consultacnpj.com/cnpj/")
navegador.maximize_window()
t.sleep(3)
navegador.find_element(By.XPATH, '//*[@id="modal"]/div/div[2]/div/div[2]/a[1]').click()

cnpjs = ["45997418000153", "72273196001090", "33000167000101"]

for cnpj in cnpjs:
    input = navegador.find_element(By.XPATH, '//*[@id="__layout"]/div/div[2]/div/div/div/div[2]/div[1]/div[2]/div[1]/div[2]/div/div/div/input')
    input.clear()
    input.send_keys(cnpj)
    t.sleep(1)
    texto = navegador.find_element(By.XPATH, '//*[@id="company-data"]')
    with open(f'{str(cnpj)}.csv', 'w', encoding='utf-8') as csv:
        csv.write(texto.text)
    t.sleep(2)

navegador.quit()
