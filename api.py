import allure
import requests

from urls import API_RECIPES_URL, TOKEN_LOGIN_URL, TOKEN_LOGOUT_URL, USERS_URL


class FoodgramApi:
    def __init__(self):
        self.session = requests.Session()

    @allure.step("Создать пользователя через API")
    def register(self, user):
        response = self.session.post(USERS_URL, json=user.payload(), timeout=30)
        response.raise_for_status()
        user.id = response.json()["id"]

    @allure.step("Получить токен временного пользователя")
    def login(self, user):
        response = self.session.post(
            TOKEN_LOGIN_URL,
            json={"email": user.email, "password": user.password}, timeout=30,
        )
        response.raise_for_status()
        user.token = response.json()["auth_token"]
        self.session.headers["Authorization"] = f"Token {user.token}"

    @allure.step("Удалить рецепты временного пользователя")
    def delete_recipes(self, user):
        response = self.session.get(
            API_RECIPES_URL, params={"author": user.id, "limit": 100}, timeout=30,
        )
        response.raise_for_status()
        for recipe in response.json()["results"]:
            if recipe["author"]["id"] != user.id:
                raise RuntimeError("API вернул рецепт другого пользователя")
            self.session.delete(f"{API_RECIPES_URL}{recipe['id']}/", timeout=30).raise_for_status()

    @allure.step("Отозвать токен временного пользователя")
    def logout(self):
        self.session.post(TOKEN_LOGOUT_URL, timeout=30).raise_for_status()

    def close(self):
        self.session.close()
