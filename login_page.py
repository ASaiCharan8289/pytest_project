import pytest
import time
from selenium import webdriver



url = "https://documenter.getpostman.com/view/4012288/TzK2bEa8"
driver = webdriver.Chrome(url)
driver.implicitly_wait(10)
driver.maximize_window()
driver.close()


