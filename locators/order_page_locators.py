from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Имя"]',
    )  # Поле «Имя»
    LAST_NAME_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Фамилия"]',
    )  # Поле «Фамилия»
    ADDRESS_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Адрес: куда привезти заказ"]',
    )  # Поле «Адрес»
    METRO_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Станция метро"]',
    )  # Поле «Станция метро»
    PHONE_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Телефон: на него позвонит курьер"]',
    )  # Поле «Телефон»
    NEXT_BUTTON = (
        By.XPATH,
        '//button[text()="Далее"]',
    )  # Кнопка «Далее»
    DELIVERY_DATE_INPUT = (
        By.XPATH,
        '//input[@placeholder="* Когда привезти самокат"]',
    )  # Поле даты доставки
    RENTAL_PERIOD_INPUT = (
        By.CLASS_NAME,
        'Dropdown-arrow',
    )  # Выпадающий список срока аренды
    BLACK_COLOR_CHECKBOX = (
        By.ID,
        'black',
    )  # Чекбокс чёрного цвета
    GREY_COLOR_CHECKBOX = (
        By.ID,
        'grey',
    )  # Чекбокс серого цвета
    COMMENT_INPUT = (
        By.XPATH,
        '//input[@placeholder="Комментарий для курьера"]',
    )  # Поле комментария
    ORDER_BUTTON = (
        By.XPATH,
        '(//button[text()="Заказать"])[last()]',
    )  # Кнопка оформления заказа
    CONFIRM_BUTTON = (
        By.XPATH,
        '//button[text()="Да"]',
    )  # Кнопка подтверждения заказа
    SUCCESS_MESSAGE = (
        By.XPATH,
        '//div[contains(@class, "Order_ModalHeader") '
        'and contains(., "Заказ оформлен")]',
    )  # Сообщение об успешном оформлении

    @staticmethod
    def metro_station(station):
        return By.XPATH, f'//div[text()="{station}"]'

    @staticmethod
    def rental_period(period):
        return By.XPATH, f'//div[text()="{period}"]'
