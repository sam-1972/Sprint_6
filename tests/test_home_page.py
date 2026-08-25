import allure
import pytest

from data import FAQ_ANSWERS
from pages.dzen_page import DzenPage
from pages.home_page import HomePage
from urls import Urls


@allure.feature('Главная страница')
class TestFaq:

    @allure.story('Раздел «Вопросы о важном»')
    @pytest.mark.parametrize(
        'index, expected_answer',
        list(enumerate(FAQ_ANSWERS)),
        ids=[f'question_{number}' for number in range(1, 9)],
    )
    def test_faq_answer_matches_question(
        self,
        driver,
        index,
        expected_answer,
    ):
        allure.dynamic.title(
            f'Ответ на вопрос №{index + 1} соответствует ожидаемому'
        )
        home_page = HomePage(driver)
        home_page.accept_cookies()

        actual_answer = home_page.get_faq_answer_text(index)

        assert actual_answer == expected_answer


@allure.feature('Навигация по логотипам')
class TestLogos:

    @allure.title(
        'Логотип «Самокат» открывает главную страницу сервиса'
    )
    def test_scooter_logo_opens_main_page(self, driver):
        home_page = HomePage(driver)
        home_page.accept_cookies()
        home_page.click_top_order_button()

        home_page.click_scooter_logo()

        assert home_page.wait_for_url(Urls.MAIN_PAGE)
        assert home_page.is_main_title_displayed()

    @allure.title(
        'Логотип Яндекса открывает главную страницу Дзена'
    )
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        home_page = HomePage(driver)
        dzen_page = DzenPage(driver)
        home_page.accept_cookies()

        home_page.click_yandex_logo()

        assert dzen_page.wait_until_opened()
        assert Urls.DZEN_DOMAIN in dzen_page.get_current_url()
