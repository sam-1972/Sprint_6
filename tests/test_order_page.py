import allure
import pytest

from data import ORDER_CASES
from pages.home_page import HomePage
from pages.order_page import OrderPage


@allure.feature('Оформление заказа')
class TestOrderPage:

    @allure.story('Позитивный сценарий заказа самоката')
    @pytest.mark.parametrize(
        'entry_point, order_data',
        ORDER_CASES,
        ids=['top_order_button', 'bottom_order_button'],
    )
    def test_order_scooter_success(
        self,
        driver,
        entry_point,
        order_data,
    ):
        allure.dynamic.title(
            f'Успешный заказ через кнопку: {entry_point}'
        )
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.accept_cookies()

        home_page.open_order_form(entry_point)
        order_page.create_order(order_data)

        assert order_page.is_success_message_displayed()
