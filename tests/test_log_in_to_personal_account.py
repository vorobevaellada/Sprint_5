from data import Data
from locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
"""Вход
Проверь:
· вход по кнопке «Войти в аккаунт» на главной,
· вход через кнопку «Личный кабинет»,
· вход через кнопку в форме регистрации,
· вход через кнопку в форме восстановления пароля.
 
Вопросы:
1.      Что именно входит в тест кейс «вход по кнопке «Войти в аккаунт» на главной»? Нажать «Войти в аккаунт», после чего сразу заполнять поля ввода? Требование слишком обобщенное
2.      «вход через кнопку «Личный кабинет»». Тут нажать «Личный кабинет» и сразу начать вводить значения в поля ввода?
3.      «вход через кнопку в форме регистрации» Я правильно понимаю этот тест-кейс: Нажать «Личный кабинет», нажать «Зарегистрироваться», нажать «Войти», ввести значения в поля ввода?
4.      «вход через кнопку в форме восстановления пароля» Тут такой кейс: клик по «Личный кабинет», клик по «Восстановить пароль», «Войти», Заполнить форму??
5.      В задании сказано проверить Вход, куда именно мы должны войти и по какому локатору или урлу или еще по чему мы должны убедиться, что вошли куда надо?
Можно очень конкретные и развернутые ответы, пожалуйста, т.к. я особо непонятливая…

1
Сегодня

Камил Иксанов [Наставник]
15:43
Привет!
1.Да, сразу на главной нажимаешь "Войти в аккаунт" и заполняешь поля ввода
2.Так и есть
3. Либо так, либо сразу открыть вкладку на нужной странице "https://stellarburgers.education-services.ru/register" 
4. Либо так как ты написала, либо открыть по прямой ссылке и попробовать войти "https://stellarburgers.education-services.ru/forgot-password"
5. Да, надо будет проверить что ты вошла под правильной учетной записью и там отображаются правильные данные"""
class TestLogInToPersonalAccount:

    def login_from_homepage(self, driver): #Осуществляет вход в аккаунт путем нажатия кнопки 'Войти в аккаунт' на главной странице
        
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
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

        # Проверяем текущий URL
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, f"Ошибка: после входа оказались на другой странице ({current_url}), должны были вернуться на {Data.STAND_URL}"

    def login_via_personal_account(self, driver): #Осуществляет вход в аккаунт путем нажатия кнопки 'Личный кабинет' на главной странице
        
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Личный кабинет" и кликаем на неё
        personal_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT)
        )
        personal_account_button.click()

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

        # Проверяем текущий URL
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, f"Ошибка: после входа оказались на другой странице ({current_url}), должны были вернуться на {Data.STAND_URL}"

    def login_via_registration_form_button(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Перейти на страницу регистрации
        self.driver.get(Data.REGISTRATION_URL)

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

        # Проверяем текущий URL
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, f"Ошибка: после входа оказались на другой странице ({current_url}), должны были вернуться на {Data.STAND_URL}"
    
    def login_via_password_recovery_form(self, driver): # вход через кнопку в форме востановления пароля
    
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Перейти на страницу "Востановление пароля"
        self.driver.get(Data.PASSWORD_RECOVERY)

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

        # Проверяем текущий URL
        current_url = self.driver.current_url
        assert current_url == Data.STAND_URL, f"Ошибка: после входа оказались на другой странице ({current_url}), должны были вернуться на {Data.STAND_URL}"
    



