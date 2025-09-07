import pytest

from selenium import webdriver

url = "https://automationexercise.com/"


def driver():
    driver = webdriver.Chrome()
    driver.get(url)
    driver.maximize_window()
    yield driver

    driver.quit()
