from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    def find_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def find_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator):
        element = self.find_clickable(locator)

        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script(
                'arguments[0].click();',
                element,
            )

    def type_text(self, locator, text):
        self.find_visible(locator).send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def scroll_to(self, locator):
        element = self.find_visible(locator)
        self.driver.execute_script(
            'arguments[0].scrollIntoView({block: "center"});',
            element,
        )

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url(self, url):
        return self.wait.until(EC.url_to_be(url))

    def wait_for_url_contains(self, value):
        return self.wait.until(EC.url_contains(value))

    def switch_to_new_window(self, previous_windows):
        self.wait.until(EC.new_window_is_opened(previous_windows))
        new_window = next(
            window
            for window in self.driver.window_handles
            if window not in previous_windows
        )
        self.driver.switch_to.window(new_window)
