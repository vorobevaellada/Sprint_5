import uuid
from data import Data
from locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin: 

    def test_successful_registration(self, driver): #Проверяет успешную регистрацию пользователя
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Личный кабинет" и кликаем на неё
        personal_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT)
        )
        personal_account_button.click()

        # Подождать появления кнопки "Зарегистрироваться" и кликаем на неё
        register_button = self.wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        )
        register_button.click()

        # Генерируем случайный email в нужном формате (логин@домен)
        unique_login = str(uuid.uuid4())[:8]
        random_email = f"{unique_login}@ya.ru"

        # Заполняем поля формы
        name_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.NAME_INPUT)
        )
        name_input_field.send_keys("Ellada")

        email_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT)
        )
        email_input_field.send_keys(random_email)  # Используем случайно созданный email

        password_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT)
        )
        password_input_field.send_keys("SecurePassw0rd!")

        # Ждём появления кнопки "Зарегистрироваться" внутри формы и кликаем на неё
        final_register_button = self.wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        )
        final_register_button.click()

        # Проверяем успешную регистрацию путем проверки текущего URL страницы
        current_url = self.driver.current_url
        assert current_url == Data.LOGIN_PAGE_URL, \
               f"Переадресация на страницу {Data.LOGIN_PAGE_URL} не произошла!"


    def test_error_registration(self, driver): #Проверяет ошибку регистрации
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Открываем стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появление кнопки "Личный кабинет" и кликаем на неё
        personal_account_button = self.wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT)
        )
        personal_account_button.click()

        # Подождать появления кнопки "Зарегистрироваться" и кликаем на неё
        register_button = self.wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        )
        register_button.click()

        # Генерируем случайный email в нужном формате (логин@домен)
        unique_login = str(uuid.uuid4())[:8]
        random_email = f"{unique_login}@ya.ru"

        # Заполняем поля формы
        name_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.NAME_INPUT)
        )
        name_input_field.send_keys("Ellada")

        email_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT)
        )
        email_input_field.send_keys(random_email)  # Используем случайно созданный email

        password_input_field = self.wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_INPUT)
        )
        password_input_field.send_keys("Secur") #ввод некорректного пароля

        # Ждём появления кнопки "Зарегистрироваться" внутри формы и кликаем на неё
        final_register_button = self.wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        )
        final_register_button.click()

        
        # Проверить, что на странице осталась ошибка регистрации
        error_message = self.wait.until(
            EC.visibility_of_element_located(Locators.ERROR_MESSAGE)
        )
        assert "Некорректный пароль" in error_message.text, f"Ошибка: Ошибка регистрации не обнаружена, текст: {error_message.text}"