from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 10)

    # Авторизация
    user_name = driver.find_element(By.ID, "user-name")
    user_name.send_keys("standard_user")

    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    # Добавление в корзину товаров
    backpack = wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    )
    backpack.click()

    t_shirt = wait.until(
        EC.element_to_be_clickable((
            By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"))
    )
    t_shirt.click()

    onesie = wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-onesie"))
    )
    onesie.click()

    # Переход в корзину
    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
    ).click()

    # Checkout
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

    # Заполнение формы
    driver.find_element(By.ID, "first-name").send_keys("Anastasia")
    driver.find_element(By.ID, "last-name").send_keys("Melnikova")
    driver.find_element(By.ID, "postal-code").send_keys("443106")

    # Нажимаем Continue
    driver.find_element(By.ID, "continue").click()

    # Читаем итоговую стоимость
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    total_label = wait.until(
        EC.visibility_of_element_located((
            By.CLASS_NAME, "summary_total_label"))
    )
    total_text = total_label.text

    assert total_text == "Total: $58.29"

    driver.quit()
