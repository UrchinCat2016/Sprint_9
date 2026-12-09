from helpers import make_user
from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage
from pages.registration_page import RegistrationPage
from urls import SIGN_IN_PATH


class TestRegistration:
    def test_registration_opens_login_form(self, driver):
        user = make_user()
        navigation = NavigationPage(driver)
        navigation.open()
        navigation.go_to_registration()
        RegistrationPage(driver).register(user)
        login = LoginPage(driver)

        assert login.current_path() == SIGN_IN_PATH
        assert login.form_is_visible()
