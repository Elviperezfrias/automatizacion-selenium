import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import os
import random

# ⚙️ CONFIGURACIÓN GLOBAL


MODO_DEMO = True
BASE_URL = "https://opensource-demo.orangehrmlive.com"

os.makedirs("screenshots", exist_ok=True)

# ⏱ FUNCIONES AUXILIARES


def pausa(min_s=2, max_s=4):
    if MODO_DEMO:
        time.sleep(random.uniform(min_s, max_s))
    else:
        time.sleep(random.uniform(0.5, 1))

def escribir_lento(elemento, texto):
    for letra in texto:
        elemento.send_keys(letra)
        time.sleep(random.uniform(0.2, 0.5))
    pausa(1, 2)

def click_lento(driver, elemento):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elemento)
    pausa(1, 2)
    driver.execute_script("arguments[0].click();", elemento)
    pausa(2, 3)

def captura(driver, nombre):
    driver.save_screenshot(f"screenshots/{nombre}")

def click_save(wait, driver):
    boton = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//button[@type='submit' and normalize-space()='Save']"
    )))
    click_lento(driver, boton)


@pytest.fixture
def driver():
    service = Service("msedgedriver.exe")
    driver = webdriver.Edge(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()





# ➕ TEST 2: CREAR EMPLEADO


def test_crear_empleado(driver):
    wait = WebDriverWait(driver, 15)

    nombre = "juan"
    apellido = "Perd"

    driver.get(BASE_URL)

    # LOGIN
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()


    wait.until(EC.url_contains("dashboard"))

    # IR A PIM
    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PIM"))))
    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Add Employee"))))

    wait.until(EC.presence_of_element_located((By.NAME, "firstName")))

    escribir_lento(driver.find_element(By.NAME, "firstName"), nombre)
    escribir_lento(driver.find_element(By.NAME, "lastName"), apellido)
    captura(driver, "01_creado.png")
 
    click_save(wait, driver)

    wait.until(EC.presence_of_element_located((By.XPATH, "//h6[text()='Personal Details']")))
   

    assert True


# -----------------------
# 🔍 TEST 3: BUSCAR EMPLEADO
# -----------------------

def test_buscar_empleado(driver):
    wait = WebDriverWait(driver, 15)
    nombre = "juan"

    driver.get(BASE_URL)

    # LOGIN
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    wait.until(EC.url_contains("dashboard"))

    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PIM"))))
    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Employee List"))))

    campo = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Type for hints...']")))
    campo.send_keys(nombre)
    campo.send_keys(Keys.ENTER)

    click_lento(driver, wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))))

    wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='row']")))

    captura(driver, "02_busqueda.png")

    assert True

# -----------------------
# ✏️ TEST 4: EDITAR EMPLEADO
# -----------------------

def test_editar_empleado(driver):
    wait = WebDriverWait(driver, 15)
    nombre = "juan"

    driver.get(BASE_URL)

    # LOGIN
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    wait.until(EC.url_contains("dashboard"))

    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PIM"))))

    boton_editar = wait.until(EC.element_to_be_clickable((By.XPATH, "//i[contains(@class,'pencil')]/ancestor::button")))
    click_lento(driver, boton_editar)

    campo_nombre = wait.until(EC.presence_of_element_located((By.NAME, "firstName")))

    # 🔹 Esperar a que el campo tenga valor (IMPORTANTE)
    wait.until(lambda d: campo_nombre.get_attribute("value") != "")

    time.sleep(2)

    # 🔹 Borrado REAL (mucho más confiable que clear)
    campo_nombre.send_keys(Keys.CONTROL + "a")
    campo_nombre.send_keys(Keys.DELETE)

    time.sleep(2)

    # 🔹 Escribir nuevo valor
    escribir_lento(campo_nombre, nombre + "X")

    time.sleep(3)

    click_save(wait, driver)

    time.sleep(3)

    captura(driver, "03_editado.png")

    assert True

# -----------------------
# 🗑 TEST 5: ELIMINAR EMPLEADO
# -----------------------


def test_eliminar_empleado(driver):
    wait = WebDriverWait(driver, 15)
    nombre = "juanX"

    driver.get(BASE_URL)

    # LOGIN
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    wait.until(EC.url_contains("dashboard"))

    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PIM"))))
    click_lento(driver, wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Employee List"))))

    campo = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Type for hints...']")))
    campo.send_keys(nombre)
    campo.send_keys(Keys.ENTER)

    click_lento(driver, wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))))

    boton_delete = wait.until(EC.element_to_be_clickable((By.XPATH, "//i[contains(@class,'trash')]/ancestor::button")))
    click_lento(driver, boton_delete)

    boton_confirmar = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Yes, Delete')]")))
    click_lento(driver, boton_confirmar)

    captura(driver, "04_eliminado.png")
    assert True