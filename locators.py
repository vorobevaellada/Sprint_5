from selenium.webdriver.common.by import By

class Locators:
    
    PERSONAL_ACCOUNT = (By.XPATH, "//*[text() = 'Личный Кабинет']") # Кнопка "Личный Кабинет" на главной странице стенда
    
    REGISTER_BUTTON = (By.XPATH, "//*[text()='Зарегистрироваться']") #кнопка "Зарегистрироваться" в "Личном кабинете"
    
    NAME_INPUT = (By.XPATH, "(//input[@class='text input__textfield text_type_main-default input__textfield-disabled'])[1]") # Поле ввода имени на странице регистрации
    EMAIL_INPUT = (By.XPATH, "(//input[@class='text input__textfield text_type_main-default input__textfield-disabled'])[2]") # Поле ввода почты на странице регистрации
    PASSWORD_INPUT = (By.XPATH, "(//input[@class='text input__textfield text_type_main-default input__textfield-disabled'])[3]") # Поле ввода пароля на странице регистрации
    
    ERROR_MESSAGE = (By.XPATH, "//*[text()='Некорректный пароль']") #надпись при невернов пароле при регистрации
    
    LOG_IN = (By.XPATH, "//*[text()='Войти']") # Кнопка "Войти" в личном кабинете

    LOG_IN_ACCAUNT = (By.XPATH, "//*[text()='Войти в аккаунт']") # Кнопка "Войти в аккаунт" в личном кабинете
    
    EMAIL_INPUT_LOG = (By.XPATH, "(//input[@class='text input__textfield text_type_main-default'])[1]") # Поле ввода почты на странице "Войти в аккаунт"
    PASSWORD_INPUT_LOG = (By.XPATH, "(//input[@class='text input__textfield text_type_main-default'])[2]") # Поле ввода пароля на странице "Войти в аккаунт"
    
# Конструктор:

    BUNS_SECTION_DIV = (By.XPATH, "//div[@style='display: flex;']") #Кнопка секции "Булки"
    BUNS_SECTION_HEADER = (By.XPATH, "//h2[text()='Булки']") # Раздел "Булки" для проверки
    SAUCES_SECTION = (By.XPATH, "//span[text()='Соусы']") # Кнопка секции "Соусы"
    BUNS_SECTION_HEADER = (By.XPATH, "//*[contains(@class,'text text_type_main-medium mb-6 mt-10')][text()='Соусы']") # Раздел "Соусы" для проверки
    FILLINGS_SECTION = (By.XPATH, "//span[text()='Начинки']") # Кнопка секции "Начинки"
    FILLINGS_SECTION_HEADER = (By.XPATH, "//*[contains(@class,'text text_type_main-medium mb-6 mt-10')][text()='Начинки']") # Раздел "Начинки" для проверки

    LOGO_STELLAR_BURGER = (By.XPATH, '//*[@filter="url(#filter0_f)"]')  # Логотип "Stellar Burger"

    EXIT_ACCAUNT = (By.XPATH, "//button[.='Выход']") # Кнопка "Выход" в личном кабинете

    BUTTON_CONSTRUCTOR = (By.XPATH, "//p[@class='AppHeader_header__linkText__3q_va ml-2'][text()='Конструктор']") # Кнопка "Конструктор" в личном кабинете

    
    