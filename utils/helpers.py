from selenium import webdriver
from selenium.webdriver.common.by import By     #Para seleccionaf por el class ID
from selenium.webdriver.edge.options import Options
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
import time


URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def get_driver():

    options = Options()
    options.add_argument('--start-maximized')
    
    
    #Instalación driver
    service = Service("C:\\WebDriver\\msedgedriver.exe")
    driver = webdriver.Edge(service=service)
    
    time.sleep(5)

    return driver



def login_saucedemo( driver ):
    
    driver.get(URL)
    
    #Ingresar las credenciales
    driver.find_element(By.NAME,'user-name').send_keys(USERNAME)
    driver.find_element(By.NAME,'password').send_keys(PASSWORD)
    driver.find_element(By.ID,'login-button').click()
    
    time.sleep(7)