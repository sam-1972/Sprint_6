import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Заполнить первую часть формы заказа')
    def fill_customer_form(self, order_data):
        self.type_text(
            OrderPageLocators.NAME_INPUT,
            order_data['name'],
        )
        self.type_text(
            OrderPageLocators.LAST_NAME_INPUT,
            order_data['last_name'],
        )
        self.type_text(
            OrderPageLocators.ADDRESS_INPUT,
            order_data['address'],
        )
        self.type_text(
            OrderPageLocators.METRO_INPUT,
            order_data['metro'],
        )
        self.click(
            OrderPageLocators.metro_station(order_data['metro'])
        )
        self.type_text(
            OrderPageLocators.PHONE_INPUT,
            order_data['phone'],
        )
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнить вторую часть формы заказа')
    def fill_rental_form(self, order_data):
        self.type_text(
            OrderPageLocators.DELIVERY_DATE_INPUT,
            order_data['delivery_date'],
        )
        self.click(OrderPageLocators.RENTAL_PERIOD_INPUT)
        self.click(
            OrderPageLocators.rental_period(
                order_data['rental_period']
            )
        )

        color_locator = {
            'black': OrderPageLocators.BLACK_COLOR_CHECKBOX,
            'grey': OrderPageLocators.GREY_COLOR_CHECKBOX,
        }[order_data['color']]
        self.click(color_locator)

        self.type_text(
            OrderPageLocators.COMMENT_INPUT,
            order_data['comment'],
        )
        self.click(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Подтвердить оформление заказа')
    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_BUTTON)

    @allure.step('Оформить заказ самоката')
    def create_order(self, order_data):
        self.fill_customer_form(order_data)
        self.fill_rental_form(order_data)
        self.confirm_order()

    @allure.step('Проверить сообщение об успешном оформлении заказа')
    def is_success_message_displayed(self):
        return self.find_visible(
            OrderPageLocators.SUCCESS_MESSAGE
        ).is_displayed()
