from selenium.webdriver.common.by import By


class NavigationLocators:
    SIGN_UP = (By.LINK_TEXT, "Создать аккаунт")
    SIGN_IN = (By.LINK_TEXT, "Войти")
    CREATE_RECIPE = (By.LINK_TEXT, "Создать рецепт")
    LOGOUT = (By.LINK_TEXT, "Выход")


class RegistrationLocators:
    FIRST_NAME = (By.NAME, "first_name")
    LAST_NAME = (By.NAME, "last_name")
    USERNAME = (By.NAME, "username")
    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.CSS_SELECTOR, "form button")


class LoginLocators:
    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    FORM = (By.CSS_SELECTOR, "form")
    TITLE = (By.TAG_NAME, "h1")
    SUBMIT = (By.CSS_SELECTOR, "form button")


class RecipeFormLocators:
    NAME = (By.XPATH, "//label[div[text()='Название рецепта']]/input")
    INGREDIENT = (By.CSS_SELECTOR, "input[class*='ingredientsInput']")
    AMOUNT = (By.CSS_SELECTOR, "input[class*='ingredientsAmountValue']")
    ADD_INGREDIENT = (By.XPATH, "//div[text()='Добавить ингредиент']")
    ADDED_INGREDIENT = (By.CSS_SELECTOR, "div[class*='ingredientsAdded']")
    COOKING_TIME = (By.XPATH, "//label[div[text()='Время приготовления']]/input")
    DESCRIPTION = (By.TAG_NAME, "textarea")
    IMAGE = (By.CSS_SELECTOR, "input[type='file']")
    SUBMIT = (By.CSS_SELECTOR, "form button:not([type='button'])")

    @staticmethod
    def ingredient_option(name):
        return (By.XPATH, f"//div[contains(@class,'styles_container')]/div[text()='{name}']")


class RecipeDetailsLocators:
    TITLE = (By.CSS_SELECTOR, "h1[class*='single-card__title']")
    IMAGE = (By.CSS_SELECTOR, "img[class*='single-card__image']")
