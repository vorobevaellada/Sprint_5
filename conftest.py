import pytest
from selenium import webdriver


@pytest.fixture(scope="function") #для каждой функции в тесте отдельно
def driver():
    driver = webdriver.Chrome()
    yield driver #пока тесту он нужен
    driver.quit() #закрой драйвер
