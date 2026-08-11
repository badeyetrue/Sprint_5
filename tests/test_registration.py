import time
from locators import AuthLocators
from conftest import generate_cohort_email, generate_random_password, create_masked_driver

MAIN_URL = "https://stellarburgers.education-services.ru/"

def test_registration_success():
    """Проверка успешной регистрации с валидными динамическими данными"""
    driver = create_masked_driver()

    email = generate_cohort_email()
    password = generate_random_password(6)

    driver.get(f"{MAIN_URL}register")
    time.sleep(1)
    
    driver.find_element(*AuthLocators.REG_NAME_INPUT).send_keys("Алтай")
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.REG_SUBMIT_BUTTON).click()
    
    time.sleep(1.5)
    assert driver.current_url == f"{MAIN_URL}login"
    driver.quit()  # Закрытие браузера строго в конце теста

def test_registration_short_password_error():
    """Проверка отображения ошибки для некорректного (короткого) пароля"""
    driver = create_masked_driver()

    email = generate_cohort_email()
    password = generate_random_password(5)

    driver.get(f"{MAIN_URL}register")
    time.sleep(1)
    
    driver.find_element(*AuthLocators.REG_NAME_INPUT).send_keys("Алтай")
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.REG_SUBMIT_BUTTON).click()
    
    error_message = driver.find_element(*AuthLocators.REG_PASSWORD_ERROR)
    assert error_message.is_displayed()
    driver.quit()  # Закрытие браузера строго в конце теста


