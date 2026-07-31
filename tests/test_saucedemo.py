"""
Task 11

Author : Your Name

Objective:
1. Login to SauceDemo
2. Fetch Title
3. Fetch Current URL
4. Save Webpage Source
5. Validate using Pytest
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://www.saucedemo.com/"

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def login(driver):

    driver.get(URL)

    driver.find_element(By.ID, "user-name").send_keys(USERNAME)

    driver.find_element(By.ID, "password").send_keys(PASSWORD)

    driver.find_element(By.ID, "login-button").click()

    WebDriverWait(driver,10).until(

        EC.url_contains("inventory")
    )


# ==========================================
# Positive Test
# ==========================================

def test_login_and_fetch_details(driver):

    login(driver)

    print("\nTitle :", driver.title)

    print("Current URL :", driver.current_url)

    with open("Webpage_task_11.txt", "w", encoding="utf-8") as file:

        file.write(driver.page_source)

    assert "Swag Labs" == driver.title


# ==========================================
# Positive Test
# Validate Homepage URL
# ==========================================

def test_homepage_url(driver):

    driver.get(URL)

    assert driver.current_url == URL


# ==========================================
# Positive Test
# Validate Dashboard URL
# ==========================================

def test_dashboard_url(driver):

    login(driver)

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"


# ==========================================
# Negative Test
# Wrong Title
# ==========================================

def test_negative_title(driver):

    driver.get(URL)

    assert driver.title != "Amazon"


# ==========================================
# Negative Test
# Wrong Dashboard URL
# ==========================================

def test_negative_dashboard(driver):

    login(driver)

    assert driver.current_url != "https://www.saucedemo.com/dashboard"