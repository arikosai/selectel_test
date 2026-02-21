from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import requests

link = "https://selectel.ru"


class TestHomepage(unittest.TestCase):
    def test_homepage_status_code(self):
        response = requests.get(link)
        assert response.status_code == 200

    def test_logo_visible(self):
        browser = webdriver.Chrome()
        browser.get(link)

        logo = browser.find_element(By.CSS_SELECTOR, "a[href='/']")

        assert logo.is_displayed()

        browser.quit()

    def test_calc_clicable(self):
        browser = webdriver.Chrome()
        browser.get(link)

        wait = WebDriverWait(browser, 10)

        button = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Создать аккаунт"))
        )

        assert button.is_displayed()
        assert button.is_enabled()

        browser.quit()


if __name__ == "__main__":
    unittest.main()