import allure

from helpers import Secret
from locators.pages import RegistrationLocators
from pages.base_page import BasePage
from urls import SIGN_IN_PATH


class RegistrationPage(BasePage):
    @allure.step("Заполнить и отправить форму регистрации")
    def register(self, user):
        self.fill(RegistrationLocators.FIRST_NAME, user.first_name)
        self.fill(RegistrationLocators.LAST_NAME, user.last_name)
        self.fill(RegistrationLocators.USERNAME, user.username)
        self.fill(RegistrationLocators.EMAIL, user.email)
        self.fill(RegistrationLocators.PASSWORD, Secret(user.password))
        self.click(RegistrationLocators.SUBMIT)
        self.wait_for_path(SIGN_IN_PATH)
