import allure

from locators.pages import RecipeDetailsLocators
from pages.base_page import BasePage


class RecipeDetailsPage(BasePage):
    @allure.step("Проверить отображение карточки рецепта")
    def card_is_visible(self):
        return (self.visible(RecipeDetailsLocators.TITLE).is_displayed()
                and self.visible(RecipeDetailsLocators.IMAGE).is_displayed())

    @allure.step("Получить название созданного рецепта")
    def recipe_name(self):
        return self.visible(RecipeDetailsLocators.TITLE).text
