from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submit():
    driver = webdriver.Edge()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    first_name = driver.find_element(
        By.CSS_SELECTOR, "input[name = 'first-name']")
    first_name.send_keys("Иван")

    last_name = driver.find_element(
        By.CSS_SELECTOR, "input[name = 'last-name']")
    last_name.send_keys("Петров")

    addresse = driver.find_element(
        By.CSS_SELECTOR, "input[name = address]")
    addresse.send_keys("Ленина, 55-3")

    e_mail = driver.find_element(
        By.CSS_SELECTOR, "input[name = 'e-mail']")
    e_mail.send_keys("test@skypro.com")

    phone_number = driver.find_element(
        By.CSS_SELECTOR, "input[name = phone]")
    phone_number.send_keys("+7985899998787")

    city = driver.find_element(
        By.CSS_SELECTOR, "input[name = city]")
    city.send_keys("Москва")

    country = driver.find_element(
        By.CSS_SELECTOR, "input[name = country]")
    country.send_keys("Россия")

    job_position = driver.find_element(
        By.CSS_SELECTOR, "input[name = 'job-position']")
    job_position.send_keys("QA")

    company = driver.find_element(
        By.CSS_SELECTOR, "input[name = company]")
    company.send_keys("SkyPro")

    driver.find_element(
        By.CLASS_NAME, "btn-outline-primary").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
    )

    zip_code = driver.find_element(By.ID, "zip-code")
    classes = zip_code.get_attribute("class")
    assert "alert-danger" in classes

    success = driver.find_elements(By.CLASS_NAME, "alert-success")
    assert len(success) == 9
    for element in success:
        classes = element.get_attribute("class")
        assert "alert-success" in classes

    driver.quit()
