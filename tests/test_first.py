import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

BASE_URL = "http://localhost:3000"
LOGIN = f"{BASE_URL}/login"


@pytest.mark.first
def test_open_login():
    opts = Options()

    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1280,900")
    driver = webdriver.Chrome(options=opts)

    driver.get(LOGIN)

    assert driver.title == "Task Management Board"
    assert driver.current_url == LOGIN

    element_authorization_form = driver.find_element(By.CSS_SELECTOR, ".hero.hero--home.auth-form-container")
    assert element_authorization_form.is_displayed()
