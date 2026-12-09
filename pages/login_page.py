import allure

from data import LOGIN_TITLE
from helpers import Secret
from locators.pages import LoginLocators
from pages.base_page import BasePage
from urls import RECIPES_PATH


class LoginPage(BasePage):
    @allure.step("Проверить отображение формы авторизации")
    def form_is_visible(self):
        return (self.visible(LoginLocators.FORM).is_displayed()
                and self.visible(LoginLocators.TITLE).text == LOGIN_TITLE
                and self.visible(LoginLocators.EMAIL).is_displayed()
                and self.visible(LoginLocators.PASSWORD).is_displayed()
                and self.visible(LoginLocators.SUBMIT).is_displayed())

    @allure.step("Войти в созданный учебный аккаунт")
    def login(self, user):
        self.fill(LoginLocators.EMAIL, user.email)
        self.fill(LoginLocators.PASSWORD, Secret(user.password))
        self.click(LoginLocators.SUBMIT)
        self.wait_for_path(RECIPES_PATH)
