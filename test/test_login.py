from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage
from urls import RECIPES_PATH


class TestLogin:
    def test_login_opens_recipes_and_shows_logout(self, driver, registered_user):
        navigation = NavigationPage(driver)
        navigation.open()
        navigation.go_to_login()
        LoginPage(driver).login(registered_user)

        assert navigation.current_path() == RECIPES_PATH
        assert navigation.logout_is_visible()
