import allure

from pages.base_page import BasePage
from urls import Urls


class DzenPage(BasePage):

    @allure.step('Дождаться открытия страницы Дзена')
    def wait_until_opened(self):
        return self.wait_for_url_contains(Urls.DZEN_DOMAIN)
