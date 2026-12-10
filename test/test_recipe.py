from data import RECIPE_DATA
from helpers import make_recipe_name
from pages.navigation_page import NavigationPage
from pages.recipe_details_page import RecipeDetailsPage
from pages.recipe_form_page import RecipeFormPage


class TestRecipeCreation:
    def test_created_recipe_card_shows_entered_name(self, driver, logged_in):
        recipe = {**RECIPE_DATA, "name": make_recipe_name()}
        NavigationPage(driver).go_to_recipe_creation()
        RecipeFormPage(driver).create(recipe)
        details = RecipeDetailsPage(driver)

        assert details.card_is_visible()
        assert details.recipe_name() == recipe["name"]
