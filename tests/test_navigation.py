import time
from locators import MainLocators, AuthLocators
from conftest import register_new_user_automatically, create_masked_driver

MAIN_URL = "https://stellarburgers.education-services.ru/"

def login_and_go_to_main(driver):
    """Предусловие: создание и авторизация случайного пользователя"""
    email, password = register_new_user_automatically(driver)
    driver.get(f"{MAIN_URL}login")
    time.sleep(1)
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.LOGIN_SUBMIT_BUTTON).click()
    time.sleep(1.5)

def test_navigate_to_personal_cabinet():
    """Проверка перехода по клику на 'Личный кабинет'"""
    driver = create_masked_driver()
    login_and_go_to_main(driver)
    
    driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
    time.sleep(1.5)
    assert f"{MAIN_URL}account/profile" in driver.current_url
    driver.quit()  # Закрытие браузера строго в конце теста

def test_navigate_from_cabinet_to_constructor_via_link():
    """Проверка перехода из личного кабинета в конструктор по клику на 'Конструктор'"""
    driver = create_masked_driver()
    login_and_go_to_main(driver)
    driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
    time.sleep(1)
    
    driver.find_element(*MainLocators.CONSTRUCTOR_BUTTON).click()
    time.sleep(1)
    assert driver.current_url == MAIN_URL
    driver.quit()  # Закрытие браузера строго в конце теста

def test_navigate_from_cabinet_to_constructor_via_logo():
    """Проверка перехода из личного кабинета в конструктор по клику на логотип"""
    driver = create_masked_driver()
    login_and_go_to_main(driver)
    driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
    time.sleep(1)
    
    driver.find_element(*MainLocators.LOGO_STELLAR_BURGERS).click()
    time.sleep(1)
    assert driver.current_url == MAIN_URL
    driver.quit()  # Закрытие браузера строго в конце теста

def test_constructor_tabs_switching():
    """Проверка, что работают переходы к разделам: 'Булки', 'Соусы', 'Начинки'"""
    driver = create_masked_driver()
    driver.get(MAIN_URL)
    time.sleep(1.5)
    
    # 1. Переключаемся на 'Соусы'
    driver.find_element(*MainLocators.SAUCES_TAB).click()
    time.sleep(0.5)  # Даем React время обновить класс после скролла
    assert "type_current" in driver.find_element(*MainLocators.SAUCES_TAB).get_attribute("class")
    
    # 2. Переключаемся на 'Начинки'
    driver.find_element(*MainLocators.FILLINGS_TAB).click()
    time.sleep(0.5)  # Даем React время обновить класс после скролла
    assert "type_current" in driver.find_element(*MainLocators.FILLINGS_TAB).get_attribute("class")
    
    # 3. Возвращаемся на 'Булки'
    driver.find_element(*MainLocators.BUNS_TAB).click()
    time.sleep(0.5)  # Даем React время обновить класс после скролла
    assert "type_current" in driver.find_element(*MainLocators.BUNS_TAB).get_attribute("class")
    
    driver.quit()  # Закрытие браузера строго в конце теста


