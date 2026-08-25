# Sprint_6

Автоматизированные UI-тесты для учебного сервиса «Яндекс.Самокат».
Проект реализован на Python с использованием Selenium, Pytest,
Page Object Model и Allure.

## Покрытые сценарии

- восемь вопросов из раздела «Вопросы о важном»;
- оформление заказа с двумя наборами данных;
- оформление заказа через верхнюю и нижнюю кнопки «Заказать»;
- переход на главную страницу по логотипу «Самокат»;
- открытие главной страницы Дзена по логотипу Яндекса.

## Структура проекта

- `pages/` — классы Page Object;
- `locators/` — локаторы элементов страниц;
- `tests/` — автотесты;
- `data.py` — тестовые данные;
- `urls.py` — адреса страниц;
- `conftest.py` — фикстура браузера Firefox;
- `allure_results/` — результаты запуска для Allure.

## Установка

Создать и активировать виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate
```

Установить зависимости:

```bash
python3 -m pip install -r requirements.txt
```

## Запуск тестов

```bash
python3 -m pytest -v tests \
  --alluredir=allure_results \
  --clean-alluredir
```

## Просмотр Allure-отчёта

```bash
allure serve allure_results
```
