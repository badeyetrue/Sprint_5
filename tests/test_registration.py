import time
from locators import AuthLocators
from conftest import generate_cohort_email, generate_random_password
from data import Urls


class TestRegistration:
    """Класс, объединяющий тесты регистрации нового пользователя"""

    def test_registration_success(self, driver):
        """Проверка успешной регистрации с валидными динамическими данными"""
        email = generate_cohort_email()
        password = generate_random_password(6)

        driver.get(f"{Urls.MAIN_URL}register")
        time.sleep(1)
        
        driver.find_element(*AuthLocators.REG_NAME_INPUT).send_keys("Алтай")
        driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.REG_SUBMIT_BUTTON).click()
        
        time.sleep(1.5)
        assert driver.current_url == f"{Urls.MAIN_URL}login"

    def test_registration_short_password_error(self, driver):
        """Проверка отображения ошибки для некорректного (короткого) пароля"""
        email = generate_cohort_email()
        password = generate_random_password(5)

        driver.get(f"{Urls.MAIN_URL}register")
        time.sleep(1)
        
        driver.find_element(*AuthLocators.REG_NAME_INPUT).send_keys("Алтай")
        driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*AuthLocators.REG_SUBMIT_BUTTON).click()
        
        error_message = driver.find_element(*AuthLocators.REG_PASSWORD_ERROR)
        assert error_message.is_displayed()
