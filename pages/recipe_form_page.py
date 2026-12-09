import allure

from locators.pages import RecipeFormLocators
from pages.base_page import BasePage


class RecipeFormPage(BasePage):
    @allure.step("Заполнить и отправить рецепт")
    def create(self, recipe):
        self.fill(RecipeFormLocators.NAME, recipe["name"])
        self.fill(RecipeFormLocators.INGREDIENT, recipe["ingredient_query"])
        self.click(RecipeFormLocators.ingredient_option(recipe["ingredient_name"]))
        self.fill(RecipeFormLocators.AMOUNT, recipe["ingredient_amount"])
        self.click(RecipeFormLocators.ADD_INGREDIENT)
        self.visible(RecipeFormLocators.ADDED_INGREDIENT)
        self.fill(RecipeFormLocators.COOKING_TIME, recipe["cooking_time"])
        self.fill(RecipeFormLocators.DESCRIPTION, recipe["description"])
        self.upload_file(RecipeFormLocators.IMAGE, recipe["image"])
        self.click(RecipeFormLocators.SUBMIT)
