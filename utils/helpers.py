from selenium import webdriver
from selenium.webdriver.common.by import By     #Para seleccionaf por el class ID
from selenium.webdriver.edge.options import Options
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def get_driver():

    options = Options()
    options.add_argument('--start-maximized')
    
    
    #Instalación driver
    service = Service("C:\\WebDriver\\msedgedriver.exe")
    driver = webdriver.Edge(service=service)
    
    #time.sleep(5)
    driver.implicitly_wait(5)
    
    
    return driver



def login_saucedemo( driver ):
    
    driver.get(URL)
    
    #Ingresar las credenciales

    WebDriverWait(driver,10).until( 
        EC.element_to_be_clickable((By.NAME,'user-name') )).send_keys(USERNAME)

    #driver.find_element(By.NAME,'user-name').send_keys(USERNAME)
    driver.find_element(By.NAME,'password').send_keys(PASSWORD)
    driver.find_element(By.ID,'login-button').click()
    
    time.sleep(7)