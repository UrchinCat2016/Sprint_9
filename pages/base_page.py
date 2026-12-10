from urllib.parse import urlsplit

import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from urls import BASE_URL


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открыть страницу: {path}")
    def open(self, path):
        self.driver.get(BASE_URL + path)
        self.wait_for_path(path)

    def wait_for_path(self, path):
        self.wait.until(EC.url_to_be(BASE_URL + path))

    def current_path(self):
        return urlsplit(self.driver.current_url).path

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(getattr(value, "value", value))

    @allure.step("Загрузить фотографию рецепта")
    def upload_file(self, locator, path):
        self.wait.until(EC.presence_of_element_located(locator)).send_keys(str(path))

    def screenshot(self):
        return self.driver.get_screenshot_as_png()
