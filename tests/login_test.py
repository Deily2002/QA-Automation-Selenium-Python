from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Abrir el Navegador
driver = webdriver.Chrome()

# Maximizar la ventana del navegador
driver.maximize_window()

# Navegar a la página de inicio de sesión
driver.get("https://www.saucedemo.com/")

# Encontrar los campos de usuario y contraseña, e ingresar las credenciales
username_field = driver.find_element(By.ID, "user-name")
password_field = driver.find_element(By.ID, "password") 
username_field.send_keys("standard_user")
password_field.send_keys("secret_sauce")                        

# Hacer clic en el botón de inicio de sesión
login_button = driver.find_element(By.ID, "login-button")       
login_button.click()

# Esperar un momento para que la página cargue
time.sleep(3)

# Verificar que el inicio de sesión fue exitoso comprobando la URL o un elemento específico
assert "inventory.html" in driver.current_url, "El inicio de sesión falló"

# Cerrar el navegador
driver.quit()


