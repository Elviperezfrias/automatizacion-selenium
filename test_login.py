from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time
import os

# Crear carpeta de screenshots
os.makedirs("Screech", exist_ok=True)

# Función para escribir como humano
def escribir_lento(elemento, texto):
    for letra in texto:
        elemento.send_keys(letra)
        time.sleep(0.2)

# Configuración del driver
def iniciar_driver():
    service = Service("msedgedriver.exe")
    driver = webdriver.Edge(service=service)
    driver.get("https://opensource-demo.orangehrmlive.com")
    time.sleep(3)
    return driver







# -------------------------------
# ⚠ PRUEBA 1: CAMPOS VACÍOS
# -------------------------------
def test_login_vacio():
    driver = iniciar_driver()

    # Click sin llenar campos
    driver.find_element(By.TAG_NAME, "button").click()
    time.sleep(2)

    # Validar errores
    errores = driver.find_elements(By.CLASS_NAME, "oxd-input-field-error-message")

    if len(errores) > 0:
        print("Prueba de límites OK ")
    else:
        print("No detecta campos vacíos ")

    driver.save_screenshot("screenshots/login_vacio.png")
    driver.quit()

# -------------------------------
#  PRUEBA 2: LOGIN INCORRECTO
# -------------------------------
def test_login_incorrecto():
    driver = iniciar_driver()

    usuario = driver.find_element(By.NAME, "username")
    password = driver.find_element(By.NAME, "password")

    escribir_lento(usuario, "Admin")
    time.sleep(1)

    escribir_lento(password, "mal123")
    time.sleep(1)

    driver.find_element(By.TAG_NAME, "button").click()
    time.sleep(3)

    # Validar error
    error = driver.find_element(By.CLASS_NAME, "oxd-alert-content-text").text

    if "Invalid" in error:
        print("Prueba negativa OK ")
    else:
        print("Error no detectado ")

    driver.save_screenshot("screenshots/login_incorrecto.png")
    driver.quit()

# -------------------------------
#  PRUEBA 3: LOGIN EXITOSO
# -------------------------------
def test_login_exitoso():
    driver = iniciar_driver()

    usuario = driver.find_element(By.NAME, "username")
    password = driver.find_element(By.NAME, "password")

    escribir_lento(usuario, "Admin")
    time.sleep(1)

    escribir_lento(password, "admin123")
    time.sleep(1)

    driver.find_element(By.TAG_NAME, "button").click()
    time.sleep(4)

    if "dashboard" in driver.current_url:
        print("Login exitoso ")
    else:
        print("Login fallido ")

    driver.save_screenshot("screenshots/login_exitoso.png")
    driver.quit()


# -------------------------------
# EJECUCIÓN MANUAL
# -------------------------------
if __name__ == "__main__":
    test_login_vacio()
    test_login_incorrecto()
    test_login_exitoso()