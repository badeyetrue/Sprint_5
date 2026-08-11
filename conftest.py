import random
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from locators import AuthLocators

MAIN_URL = "https://stellarburgers.education-services.ru/"

def generate_cohort_email():
    """Генерация уникального логина в формате email по маске когорты"""
    cohort_number = "77"  # Номер вашей когорты
    random_digits = random.randint(100, 999)
    domains = ["yandex.ru", "ya.ru", "gmail.com"]
    chosen_domain = random.choice(domains)
    return f"altay_qa_{cohort_number}_{random_digits}@{chosen_domain}"

def generate_random_password(length=8):
    """Генерация случайного пароля заданной длины"""
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    return "".join(random.choice(chars) for _ in range(length))

def create_masked_driver():
    """Создание драйвера с обходом защиты хостинга и полной загрузкой скриптов React"""
    chrome_options = Options()
    # Отключаем флаг автоматизации, из-за которого сервер отдает пустую страницу без JS
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(10)  # Даем React-элементам время на отрисовку в DOM
    return driver

def register_new_user_automatically(driver):
    """Вспомогательный метод автоматической регистрации пользователя"""
    email = generate_cohort_email()
    password = generate_random_password(8)
    
    driver.get(f"{MAIN_URL}register")
    time.sleep(1.5)  # Пауза для стабильной инициализации React-компонентов
    
    driver.find_element(*AuthLocators.REG_NAME_INPUT).send_keys("Алтай")
    driver.find_element(*AuthLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.REG_SUBMIT_BUTTON).click()
    
    time.sleep(1.5)  # Ожидание завершения запроса и перехода
    return email, password



