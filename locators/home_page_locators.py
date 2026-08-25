from selenium.webdriver.common.by import By


class HomePageLocators:
    YANDEX_LOGO = (
        By.CSS_SELECTOR,
        'a[class*="Header_LogoYandex"]',
    )  # Логотип Яндекса
    SCOOTER_LOGO = (
        By.CSS_SELECTOR,
        'a[class*="Header_LogoScooter"]',
    )  # Логотип «Самокат»
    TOP_ORDER_BUTTON = (
        By.XPATH,
        '(//button[text()="Заказать"])[1]',
    )  # Верхняя кнопка «Заказать»
    BOTTOM_ORDER_BUTTON = (
        By.XPATH,
        '(//button[text()="Заказать"])[last()]',
    )  # Нижняя кнопка «Заказать»
    COOKIE_BUTTON = (
        By.ID,
        'rcc-confirm-button',
    )  # Кнопка принятия cookie
    MAIN_TITLE = (
        By.CSS_SELECTOR,
        'div[class*="Home_Header"]',
    )  # Заголовок главной страницы
    FAQ_TITLE = (
        By.XPATH,
        '//div[text()="Вопросы о важном"]',
    )  # Заголовок раздела с вопросами

    @staticmethod
    def faq_question(index):
        return By.ID, f'accordion__heading-{index}'

    @staticmethod
    def faq_answer(index):
        return By.ID, f'accordion__panel-{index}'
