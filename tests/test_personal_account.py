from data import Data
from locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TtestPersonalAccount:

    def go_to_personal_account_by_click (self, driver): #Переход по клику на "Личный кабинет"
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Открыть стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Войти в аккаунт" и кликаем на неё
        log_in_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN_ACCAUNT)
        )
        log_in_account_button.click()

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        #Заполнить форму
        # Ждем элемент поля Email и вставляем эл.почту
        email_input = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT_LOG)
        )
        email_input.send_keys('elladavorobeva31988@yandex.ru')  
        # Ждем элемент поля Пароль и вставляем пароль
        password_input = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT_LOG)
        )
        password_input.send_keys('123456')  

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        # Проверяем  URL страницы
        current_url = self.driver.current_url
        assert current_url == Data.PROFILE_PAGE_URL, \
               f"Переадресация на страницу {Data.PROFILE_PAGE_URL} не произошла!"



    def navigate_to_constructor_by_click  (self, driver): # переход из Личного кабинета  по клику на конструктор
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Открыть стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Войти в аккаунт" и кликаем на неё
        log_in_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN_ACCAUNT)
        )
        log_in_account_button.click()

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        #Заполнить форму
        # Ждем элемент поля Email и вставляем эл.почту
        email_input = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT_LOG)
        )
        email_input.send_keys('elladavorobeva31988@yandex.ru')  
        # Ждем элемент поля Пароль и вставляем пароль
        password_input = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT_LOG)
        )
        password_input.send_keys('123456')  

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        # Теперь находим кнопку "Конструктор" и кликаем на нее
        constructor_button = self.wait.until(
            EC.element_to_be_clickable(Locators.BUTTON_CONSTRUCTOR)
        )
        constructor_button.click()

         # Проверяем  URL страницы
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, \
               f"Переадресация на страницу {Data.STAND_URL} не произошла!"



    
    def click_logo_and_navigate_to_homepage  (self, driver): #Выход из личного кабинета по клику на логотип Sellar Burger
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Открыть стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Войти в аккаунт" и кликаем на неё
        log_in_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN_ACCAUNT)
        )
        log_in_account_button.click()

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        #Заполнить форму
        # Ждем элемент поля Email и вставляем эл.почту
        email_input = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT_LOG)
        )
        email_input.send_keys('elladavorobeva31988@yandex.ru')  

        # Ждем элемент поля Пароль и вставляем пароль
        password_input = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT_LOG)
        )
        password_input.send_keys('123456')  

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        # Найти логотип "stellae burger" и кликнуть на него
        logo_stellar_durger = self.wait.until(
            EC.element_to_be_clickable(Locators.LOGO_STELLAR_BURGER)
        )
        logo_stellar_durger.click()

        # Проверяем  URL страницы
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, \
               f"Переадресация на страницу {Data.STAND_URL} не произошла!"



    def logout_from_personal_account (self, driver): # выход по кнопке Выйти в личном кабинете 
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Открыть стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Войти в аккаунт" и кликаем на неё
        log_in_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN_ACCAUNT)
        )
        log_in_account_button.click()

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        #Заполнить форму
        # Ждем элемент поля Email и вставляем эл.почту
        email_input = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT_LOG)
        )
        email_input.send_keys('elladavorobeva31988@yandex.ru')  
        
        # Ждем элемент поля Пароль и вставляем пароль
        password_input = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT_LOG)
        )
        password_input.send_keys('123456')  

        # Ждем появления кнопки "Войти" и нажимаем её
        log_in_button = self.wait.until(
            EC.element_to_be_clickable(Locators.LOG_IN)
        )
        log_in_button.click()

        # Ждём появление кнопки "Выход" и кликаем на неё
        exit_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.EXIT_ACCAUNT)
        )
        exit_account_button.click()

        # Проверяем  URL страницы
        current_url = self.driver.current_url
        assert current_url == Data.LOGIN_PAGE_URL, \
               f"Переадресация на страницу {Data.LOGIN_PAGE_URL} не произошла!"




