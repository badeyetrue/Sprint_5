# tests/test_login.py
import time
from locators import MainLocators, AuthLocators, CabinetLocators
from data import Urls


class TestLogin:

    def perform_login(self, driver, email, password):
        """Вспомогательный метод заполнения формы логина"""
        driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.LOGIN_SUBMIT_BUTTON).click()
        time.sleep(1.5)

    def test_login_from_main_page_button(self, driver, register_new_user):
        """Проверка входа по кнопке 'Войти в аккаунт' на главной"""
        # Распаковываем данные созданного пользователя из фикстуры
        email, password = register_new_user
        
        driver.get(Urls.MAIN_URL)
        time.sleep(1)
        driver.find_element(*MainLocators.LOGIN_MAIN_BUTTON).click()
        self.perform_login(driver, email, password)
        
        order_button = driver.find_element(*MainLocators.ORDER_BUTTON)
        assert order_button.is_displayed()

    def test_login_from_personal_cabinet(self, driver, register_new_user):
        """Проверка входа через кнопку 'Личный кабинет' в шапке"""
        email, password = register_new_user
        
        driver.get(Urls.MAIN_URL)
        time.sleep(1)
        driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
        self.perform_login(driver, email, password)
        
        assert driver.current_url == Urls.MAIN_URL

    def test_login_from_registration_form(self, driver, register_new_user):
        """Проверка входа через кнопку в форме регистрации"""
        email, password = register_new_user
        
        driver.get(f"{Urls.MAIN_URL}register")
        time.sleep(1)
        driver.find_element(*AuthLocators.REG_SCREEN_LOGIN_LINK).click()
        self.perform_login(driver, email, password)
        
        assert driver.current_url == Urls.MAIN_URL

    def test_login_from_forgot_password_form(self, driver, register_new_user):
        """Проверка входа через кнопку в форме восстановления пароля"""
        email, password = register_new_user
        
        driver.get(f"{Urls.MAIN_URL}forgot-password")
        time.sleep(1)
        driver.find_element(*AuthLocators.FORGOT_PASSWORD_LOGIN_LINK).click()
        self.perform_login(driver, email, password)
        
        assert driver.current_url == Urls.MAIN_URL

    def test_logout_from_cabinet(self, driver, register_new_user):
        """Проверка выхода по кнопке 'Выйти' в личном кабинете"""
        email, password = register_new_user
        
        driver.get(f"{Urls.MAIN_URL}login")
        time.sleep(1)
        self.perform_login(driver, email, password)
        
        driver.find_element(*MainLocators.PERSONAL_CABINET_BUTTON).click()
        time.sleep(1)
        driver.find_element(*CabinetLocators.EXIT_BUTTON).click()
        time.sleep(1)
        
        assert driver.current_url == f"{Urls.MAIN_URL}login"


