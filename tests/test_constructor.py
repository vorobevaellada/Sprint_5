from data import Data
from locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructor: 

    def test_buns(self, driver): # проверка перехода к разделу "Булки"
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появления элемента "Булки" и кликаем на него
        buns_section_div = self.wait.until(
            EC.element_to_be_clickable(Locators.BUNS_SECTION_DIV)
        )
        buns_section_div.click()
        
        # Проверяем, что появился заголовок "Булки"
        buns_header = self.wait.until(
            EC.visibility_of_element_located(Locators.BUNS_SECTION_HEADER)
        )
        assert buns_header.is_displayed(), "Заголовок 'Булки' не отображается!"

    def test_sauces(self, driver): # Проверка перехода к разделу "Соусы"

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
        self.driver.get(Data.STAND_URL)

        # Ждём появления и кликаем на кнопку "Соусы"
        sauces_section_link = self.wait.until(
            EC.element_to_be_clickable(Locators.SAUCES_SECTION)
        )
        sauces_section_link.click()

        # Проверяем, что появился заголовок "Соусы"
        sauces_header = self.wait.until(
            EC.visibility_of_element_located(Locators.SAUCES_SECTION_HEADER)
        )
        assert sauces_header.is_displayed(), "Заголовок 'Соусы' не отображается!"

    def test_fillings(self, driver): # Проверка перехода к разделу "Начинки"

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
        # Открываем стенд
        self.driver.get(Data.STAND_URL)

         # Ждём появления и кликаем на кнопку "Начинки"
        fillings_section_link = self.wait.until(
            EC.element_to_be_clickable(Locators.FILLINGS_SECTION)
        )
        fillings_section_link.click()

        # Проверяем, что появился заголовок "Начинки"
        fillings_header = self.wait.until(
            EC.visibility_of_element_located(Locators.FILLINGS_SECTION_HEADER)
        )
        assert fillings_header.is_displayed(), "Заголовок 'Начинки' не отображается!"