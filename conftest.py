import os

import allure
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.remote.file_detector import LocalFileDetector
from selenium.webdriver.support.ui import WebDriverWait

from api import FoodgramApi
from data import BROWSER_VERSION
from helpers import make_user
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage


@pytest.fixture
def driver():
    remote_url = os.getenv("SELENOID_URL")
    options = webdriver.ChromeOptions()
    if remote_url:
        status_url = remote_url.removesuffix("/wd/hub") + "/status"
        WebDriverWait(None, 60, ignored_exceptions=(requests.RequestException,)).until(
            lambda _: requests.get(status_url, timeout=5).ok
        )
        options.browser_version = BROWSER_VERSION
        browser = webdriver.Remote(command_executor=remote_url, options=options)
        browser.file_detector = LocalFileDetector()
    else:
        options.add_argument("--remote-debugging-pipe")
        browser = webdriver.Chrome(options=options)
    browser.set_window_size(1440, 1000)
    yield browser
    browser.quit()


@pytest.fixture
def registered_user():
    user = make_user()
    api = FoodgramApi()
    try:
        api.register(user)
        api.login(user)
        yield user
    finally:
        try:
            if user.token:
                try:
                    api.delete_recipes(user)
                finally:
                    api.logout()
        finally:
            api.close()


@pytest.fixture
def logged_in(driver, registered_user):
    navigation = NavigationPage(driver)
    navigation.open()
    navigation.go_to_login()
    LoginPage(driver).login(registered_user)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when == "call" and browser is not None:
        allure.attach(BasePage(browser).screenshot(), "Экран после проверки", allure.attachment_type.PNG)
