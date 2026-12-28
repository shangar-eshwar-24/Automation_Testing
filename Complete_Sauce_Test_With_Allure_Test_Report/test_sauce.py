from selenium import webdriver
from selenium.webdriver.common.by import By
import openpyxl
import time
import pytest
import allure


# =================================
# READ EXCEL DATA
# =================================

workbook = openpyxl.load_workbook("test.xlsx")

login_sheet = workbook["Login"]

login_data = []

for row in range(2, login_sheet.max_row + 1):

    username = login_sheet.cell(row, 1).value
    password = login_sheet.cell(row, 2).value

    login_data.append((username, password))


customer_sheet = workbook["Customer"]

customer_data = []

for row in range(2, customer_sheet.max_row + 1):

    firstname = customer_sheet.cell(row, 1).value
    lastname = customer_sheet.cell(row, 2).value
    postalcode = customer_sheet.cell(row, 3).value

    customer_data.append(
        (firstname, lastname, postalcode)
    )

workbook.close()


# =================================
# PAGE OBJECT MODEL CLASS
# =================================

class SauceDemo:

    def __init__(self, driver):
        self.driver = driver

    # Login

    def login(self, username, password):

        self.driver.find_element(
            By.ID, "user-name"
        ).send_keys(username)

        self.driver.find_element(
            By.ID, "password"
        ).send_keys(password)

        self.driver.find_element(
            By.ID, "login-button"
        ).click()

        time.sleep(2)

    # Add Product

    def add_product_to_cart(self):

        self.driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

    # Open Cart

    def open_cart(self):

        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

    # Checkout

    def checkout(self):

        self.driver.find_element(
            By.ID, "checkout"
        ).click()

    # Customer Details

    def enter_customer_details(
        self, firstname, lastname, postalcode
    ):

        self.driver.find_element(
            By.ID, "first-name"
        ).send_keys(firstname)

        self.driver.find_element(
            By.ID, "last-name"
        ).send_keys(lastname)

        self.driver.find_element(
            By.ID, "postal-code"
        ).send_keys(str(postalcode))

        self.driver.find_element(
            By.ID, "continue"
        ).click()

    # Finish Order

    def finish_order(self):

        self.driver.find_element(
            By.ID, "finish"
        ).click()

    # Logout

    def logout(self):

        self.driver.find_element(
            By.ID, "react-burger-menu-btn"
        ).click()

        time.sleep(1)

        self.driver.find_element(
            By.ID, "logout_sidebar_link"
        ).click()


# =================================
# LOGIN TEST CASES
# =================================

@allure.feature("Login Module")
@allure.story("User Login")
@allure.title("Verify Login with Excel Test Data")

@pytest.mark.parametrize(
    "username,password",
    login_data
)

def test_login(username, password):

    driver = webdriver.Chrome()

    try:

        driver.maximize_window()

        driver.get("https://www.saucedemo.com/")

        sauce = SauceDemo(driver)

        sauce.login(username, password)

        if "inventory.html" in driver.current_url:

            assert "inventory.html" in driver.current_url

            print(username, "- LOGIN SUCCESS")

        else:

            error = driver.find_element(
                By.CSS_SELECTOR, "[data-test='error']"
            ).text

            assert error != ""

            print(username, "- INVALID LOGIN VERIFIED")

    finally:

        driver.quit()


# =================================
# CUSTOMER CHECKOUT TEST CASES
# =================================

@allure.feature("Checkout Module")
@allure.story("Customer Details and Order")
@allure.title("Verify Customer Checkout")

@pytest.mark.parametrize(
    "firstname,lastname,postalcode",
    customer_data
)

def test_customer(firstname, lastname, postalcode):

    driver = webdriver.Chrome()

    try:

        driver.maximize_window()

        driver.get("https://www.saucedemo.com/")

        sauce = SauceDemo(driver)

        # Login

        sauce.login("standard_user", "secret_sauce")

        assert "inventory.html" in driver.current_url

        # Add Product

        sauce.add_product_to_cart()

        # Open Cart

        sauce.open_cart()

        # Checkout

        sauce.checkout()

        # Customer Details

        sauce.enter_customer_details(
            firstname, lastname, postalcode
        )

        time.sleep(2)

        if "checkout-step-two.html" in driver.current_url:

            print("Customer Details Accepted")

            # Finish Order

            sauce.finish_order()

            confirmation = driver.find_element(
                By.CLASS_NAME, "complete-header"
            ).text

            assert confirmation == "Thank you for your order!"

            print("ORDER SUCCESSFUL")

            # Logout

            sauce.logout()

        else:

            error = driver.find_element(
                By.CSS_SELECTOR, "[data-test='error']"
            ).text

            assert error != ""

            print("CUSTOMER DETAILS REJECTED:", error)

    finally:

        driver.quit()