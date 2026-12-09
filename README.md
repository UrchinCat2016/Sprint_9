# Sprint_9: UI-тесты Продуктового помощника

Стенд: https://foodgram-frontend-1.foodgram.education-services.ru/.

Реализованы три независимых теста:

- регистрация: переход на страницу входа и отображение формы авторизации;
- авторизация: переход к рецептам и отображение кнопки "Выход";
- создание рецепта: выбор ингредиента из списка, заполнение формы,
  загрузка фотографии из `assets`, отображение карточки и заданного названия.

Тесты находятся в `test`, локаторы — в `locators`, объекты страниц — в `pages`.
Прямые обращения к браузеру при работе со страницами находятся в `BasePage`.
Тестовые данные вынесены в `data.py`, генерация уникальных значений — в `helpers.py`.
Данные рецепта передаются в `create()` аргументом.
Пользователи для предусловий создаются через API.

На проверенном стенде вход принимает имя пользователя в поле "Электронная почта".
В позитивных сценариях имя пользователя совпадает с почтой.
Удаление пользователей через `/api/users/me/` и `/api/users/{id}/` возвращает 405:
учебные аккаунты остаются на стенде. Созданные рецепты удаляются после тестов,
токены API отзываются.

## Запуск

```bash
python -m pip install -r requirements.txt
python -m pytest
allure generate allure-results --single-file -o allure-report --clean
```

Запуск в Docker с Selenoid:

```bash
docker pull selenium/standalone-chrome:4.54.0-20261124
docker compose up --build --abort-on-container-exit --exit-code-from test
docker compose down
```

Для Docker Desktop на macOS перед запуском укажи сокет:

```bash
export DOCKER_SOCKET="$HOME/.docker/run/docker.sock"
```

Allure-отчёт создаётся в `allure-report/index.html`. Исходные результаты
`allure-results` в репозиторий не добавляются.
GitHub Actions настроен в `.github/workflows/ci.yml` на push в `develop` и `main`,
а также ручной запуск. Перед запуском прежний отчёт очищается.
Новый отчёт сохраняется в артефактах запуска.

Локальный запуск от 09.12.2026: **3 passed**, 8,52 с.
Docker Compose с Selenoid от 09.12.2026: **3 passed**, 17 с.
Используется Google Chrome 158.0.8127.88 из многоархитектурного образа
`selenium/standalone-chrome:4.54.0-20261124`.
GitHub Actions от 09.12.2026: **успешный запуск**.
[Пайплайн](https://github.com/UrchinCat2016/Sprint_9/actions/runs/48239523630).
Скриншот: `screenshots/pipeline.jpg`.
Рабочая ветка: `develop`.
