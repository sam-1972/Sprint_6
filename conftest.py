import allure
import pytest
from selenium import webdriver

from urls import Urls


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f'rep_{report.when}', report)


@pytest.fixture
def driver(request):
    options = webdriver.FirefoxOptions()
    options.add_argument('-headless')

    browser = webdriver.Firefox(options=options)
    browser.set_window_size(1920, 1080)
    browser.get(Urls.MAIN_PAGE)

    yield browser

    report = getattr(request.node, 'rep_call', None)
    if report and report.failed:
        allure.attach(
            browser.get_screenshot_as_png(),
            name='Скриншот ошибки',
            attachment_type=allure.attachment_type.PNG,
        )

    browser.quit()
