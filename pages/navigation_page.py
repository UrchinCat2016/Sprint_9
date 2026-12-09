import allure

from locators.pages import NavigationLocators
from pages.base_page import BasePage
from urls import SIGN_IN_PATH


class NavigationPage(BasePage):
    @allure.step("Открыть сервис")
    def open(self):
        super().open(SIGN_IN_PATH)

    @allure.step("Перейти к регистрации")
    def go_to_registration(self):
        self.click(NavigationLocators.SIGN_UP)

    @allure.step("Перейти ко входу")
    def go_to_login(self):
        self.click(NavigationLocators.SIGN_IN)

    @allure.step("Перейти к созданию рецепта")
    def go_to_recipe_creation(self):
        self.click(NavigationLocators.CREATE_RECIPE)

    @allure.step("Проверить видимость кнопки выхода")
    def logout_is_visible(self):
        return self.visible(NavigationLocators.LOGOUT).is_displayed()
