import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):

    @allure.step('Принять cookie')
    def accept_cookies(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(
                    HomePageLocators.COOKIE_BUTTON
                )
            ).click()
        except TimeoutException:
            pass

    @allure.step('Нажать верхнюю кнопку «Заказать»')
    def click_top_order_button(self):
        self.click(HomePageLocators.TOP_ORDER_BUTTON)

    @allure.step('Нажать нижнюю кнопку «Заказать»')
    def click_bottom_order_button(self):
        self.scroll_to(HomePageLocators.BOTTOM_ORDER_BUTTON)
        self.click(HomePageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step('Открыть форму заказа через точку входа: {entry_point}')
    def open_order_form(self, entry_point):
        entry_points = {
            'top': self.click_top_order_button,
            'bottom': self.click_bottom_order_button,
        }
        entry_points[entry_point]()

    @allure.step('Открыть ответ на вопрос №{index}')
    def open_faq_answer(self, index):
        self.scroll_to(HomePageLocators.FAQ_TITLE)
        self.click(HomePageLocators.faq_question(index))

    @allure.step('Получить текст ответа на вопрос №{index}')
    def get_faq_answer_text(self, index):
        self.open_faq_answer(index)
        return self.get_text(HomePageLocators.faq_answer(index))

    @allure.step('Нажать логотип «Самокат»')
    def click_scooter_logo(self):
        self.click(HomePageLocators.SCOOTER_LOGO)

    @allure.step('Нажать логотип Яндекса')
    def click_yandex_logo(self):
        previous_windows = set(self.driver.window_handles)
        self.click(HomePageLocators.YANDEX_LOGO)
        self.switch_to_new_window(previous_windows)

    @allure.step('Проверить отображение главного заголовка')
    def is_main_title_displayed(self):
        return self.find_visible(
            HomePageLocators.MAIN_TITLE
        ).is_displayed()
