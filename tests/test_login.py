import time
from selenium.webdriver.common.by import By
from locators import MainLocators, AuthLocators, CabinetLocators
from conftest import register_new_user_automatically, create_masked_driver

MAIN_URL = "https://stellarburgers.education-services.ru/"

def perform_login(driver, email, password):
    """Вспомогательный метод заполнения формы логина"""
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.LOGIN_SUBMIT_BUTTON).click()
    time.sleep(1.5)

def test_login_from_main_page_button():
    """Проверка входа по кнопке 'Войти в аккаунт' на главной"""
    driver = create_masked_driver()
    email, password = register_new_user_automatically(driver)
    
    driver.get(MAIN_URL)
    time.sleep(1)
    driver.find_element(*MainLocators.LOGIN_MAIN_BUTTON).click()
    perform_login(driver, email, password)
    
    order_button = driver.find_element(By.XPATH, ".//button[text()='Оформить заказ']")
    assert order_button.is_displayed()
    driver.quit()  # Закрытие браузера строго в конце теста

def test_login_from_personal_cabinet():
    """Проверка входа через кнопку 'Личный кабинет' в шапке"""
    driver = create_masked_driver()
    email, password = register_new_user_automatically(driver)
    
    driver.get(MAIN_URL)
    time.sleep(1)
    driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
    perform_login(driver, email, password)
    
    assert driver.current_url == MAIN_URL
    driver.quit()  # Закрытие браузера строго в конце теста

def test_login_from_registration_form():
    """Проверка входа через кнопку в форме регистрации"""
    driver = create_masked_driver()
    email, password = register_new_user_automatically(driver)
    
    driver.get(f"{MAIN_URL}register")
    time.sleep(1)
    driver.find_element(*AuthLocators.REG_SCREEN_LOGIN_LINK).click()
    perform_login(driver, email, password)
    
    assert driver.current_url == MAIN_URL
    driver.quit()  # Закрытие браузера строго в конце теста

def test_login_from_forgot_password_form():
    """Проверка входа через кнопку в форме восстановления пароля"""
    driver = create_masked_driver()
    email, password = register_new_user_automatically(driver)
    
    driver.get(f"{MAIN_URL}forgot-password")
    time.sleep(1)
    driver.find_element(*AuthLocators.FORGOT_PASSWORD_LOGIN_LINK).click()
    perform_login(driver, email, password)
    
    assert driver.current_url == MAIN_URL
    driver.quit()  # Закрытие браузера строго в конце теста

def test_logout_from_cabinet():
    """Проверка выхода по кнопке 'Выйти' в личном кабинете"""
    driver = create_masked_driver()
    email, password = register_new_user_automatically(driver)
    
    driver.get(f"{MAIN_URL}login")
    time.sleep(1)
    perform_login(driver, email, password)
    
    driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
    time.sleep(1)
    driver.find_element(*CabinetLocators.EXIT_BUTTON).click()
    time.sleep(1)
    
    assert driver.current_url == f"{MAIN_URL}login"
    driver.quit()  # Закрытие браузера строго в конце теста

