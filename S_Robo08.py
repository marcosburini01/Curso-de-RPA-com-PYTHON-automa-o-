from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time as t

from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
navegador = webdriver.Chrome(options=chrome_options, service=Service("C:\RPA\chromedriver.exe"))

navegador.maximize_window()

navegador.get("https://busca.inpi.gov.br/pePI/servlet/LoginController?action=login")

navegador.quit()
