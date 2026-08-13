import time
from locators import MainLocators, AuthLocators
from conftest import register_new_user  # Импортируем фикстуру автоматической регистрации
from data import Urls  # Используем существующий класс Urls из вашего проекта


def login_and_go_to_main(driver, register_new_user):
    """Предусловие: создание и авторизация случайного пользователя"""
    # Получаем сгенерированные данные из фикстуры
    email, password = register_new_user
    driver.get(f"{Urls.MAIN_URL}login")
    time.sleep(1)
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.LOGIN_SUBMIT_BUTTON).click()
    time.sleep(1.5)


class TestNavigation:
    """Класс, объединяющий тесты навигации по сайту Stellar Burgers"""

    def test_navigate_to_personal_cabinet(self, driver, register_new_user):
        """Проверка перехода по клику на 'Личный кабинет'"""
        login_and_go_to_main(driver, register_new_user)
        
        driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
        time.sleep(1.5)
        assert f"{Urls.MAIN_URL}account/profile" in driver.current_url

    def test_navigate_from_cabinet_to_constructor_via_link(self, driver, register_new_user):
        """Проверка перехода из личного кабинета в конструктор по клику на 'Конструктор'"""
        login_and_go_to_main(driver, register_new_user)
        driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
        time.sleep(1)
        
        driver.find_element(*MainLocators.CONSTRUCTOR_BUTTON).click()
        time.sleep(1)
        assert driver.current_url == Urls.MAIN_URL

    def test_navigate_from_cabinet_to_constructor_via_logo(self, driver, register_new_user):
        """Проверка перехода из личного кабинета в конструктор по клику на логотип"""
        login_and_go_to_main(driver, register_new_user)
        driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
        time.sleep(1)
        
        driver.find_element(*MainLocators.LOGO_STELLAR_BURGERS).click()
        time.sleep(1)
        assert driver.current_url == Urls.MAIN_URL

    def test_constructor_tabs_switching(self, driver):
        """Проверка, что работают переходы к разделам: 'Булки', 'Соусы', 'Начинки'"""
        driver.get(Urls.MAIN_URL)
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
