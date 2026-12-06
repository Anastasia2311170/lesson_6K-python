from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calc():
    driver = webdriver.Chrome()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # В поле ввода по локатору #delay ввести значение 45
    input_numb = driver.find_element(By.ID, "delay")
    input_numb.clear()
    input_numb.send_keys("45")

    # Нажатие на кнопки 7, +, 8, =
    driver.find_element(
        By.XPATH, "//div[@class='keys']/span[contains(., '7')]").click()
    driver.find_element(
        By.XPATH, "//div[@class='keys']/span[contains(., '+')]").click()
    driver.find_element(
        By.XPATH, "//div[@class='keys']/span[contains(., '8')]").click()
    driver.find_element(
        By.XPATH, "//div[@class='keys']/span[contains(., '=')]").click()

    # Ожидание результата 15
    WebDriverWait(driver, 50).until(
        EC.text_to_be_present_in_element((By.CLASS_NAME, "screen"), "15")
    )
    # Проверка отображения результата
    screen = driver.find_element(By.CLASS_NAME, "screen")
    assert screen.text == "15"
