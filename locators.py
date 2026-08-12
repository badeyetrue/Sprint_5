# locators.py
from selenium.webdriver.common.by import By


class MainLocators:
    """Локаторы для Главной страницы и шапки сайта (Хедера)"""
    
    # Кнопка 'Войти в аккаунт' на главной странице (крупная кнопка по центру справа)
    LOGIN_MAIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    
    # Кнопка 'Личный Кабинет' в верхнем правом углу шапки сайта
    PERSONAL_CABINET_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']")
    
    # Кнопка 'Конструктор' в левой части шапки сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")
    
    # Логотип 'Stellar Burgers' по центру шапки сайта
    LOGO_STELLAR_BURGERS = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo')]/a")
    
    # Вкладка 'Булки' в разделе Конструктора
    BUNS_TAB = (By.XPATH, ".//span[text()='Булки']/parent::div")
    
    # Вкладка 'Соусы' в разделе Конструктора
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']/parent::div")
    
    # Вкладка 'Начинки' в разделе Конструктора
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']/parent::div")

    # Кнопка 'Оформить заказ' на главной странице после успешной авторизации
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")


class AuthLocators:
    """Локаторы для страниц авторизации, регистрации и восстановления пароля"""
    
    # --- Форма регистрации ---
    # Поле ввода 'Имя' на странице /register
    REG_NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")
    
    # Поле ввода 'Email' на странице /register (используется также на странице /login)
    REG_EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    
    # Поле ввода 'Пароль' на странице /register (используется также на странице /login)
    REG_PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    
    # Кнопка 'Зарегистрироваться' внизу формы регистрации
    REG_SUBMIT_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    
    # Текст ошибки 'Некорректный пароль' под полем ввода пароля при вводе менее 6 символов
    REG_PASSWORD_ERROR = (By.XPATH, ".//p[contains(@class, 'input__error') and text()='Некорректный пароль']")
    
    # --- Форма логина и переходы ---
    # Кнопка 'Войти' на форме авторизации (после ввода email и пароля)
    LOGIN_SUBMIT_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    
    # Ссылка-кнопка 'Войти' на странице регистрации для тех, кто уже зарегистрирован
    REG_SCREEN_LOGIN_LINK = (By.XPATH, ".//a[@href='/login' and text()='Войти']")
    
    # Ссылка-кнопка 'Войти' на странице восстановления пароля (/forgot-password)
    FORGOT_PASSWORD_LOGIN_LINK = (By.XPATH, ".//a[@href='/login' and text()='Войти']")


class CabinetLocators:
    """Локаторы для страницы Личного кабинета (/account/profile)"""
    
    # Кнопка 'Выход' в левом навигационном меню личного кабинета
    EXIT_BUTTON = (By.XPATH, ".//button[text()='Выход']")
