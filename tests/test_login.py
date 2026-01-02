import allure 
from login_page import LoginPage

@allure.feature("Page login")
@allure.story("Successful login")
def test_successful_login(driver):
    with allure.step("Open page"):
        page = LoginPage(driver)
        page.open()
    with allure.step("Check login"):
        page.login("standard_user", "secret_sauce")
        page.wait_for_url("https://www.saucedemo.com/inventory.html")
        assert page.is_inventory_page_opened()

@allure.feature("Page login")
@allure.story("Incorrect password")  
def test_login_with_incorrect_password(driver):
    with allure.step("Open page"):
        page = LoginPage(driver)
        page.open()
    with allure.step("Check login"):
        page.login("standard_user", "123")
        assert page.get_error_message()

@allure.feature("Page login")
@allure.story("Blocked user")  
def test_login_of_blocked_user(driver):
    with allure.step("Open page"):
        page = LoginPage(driver)
        page.open()
    with allure.step("Check login"):
        page.login("locked_out_user", "secret_sauce")
        assert page.get_error_message()

@allure.feature("Page login")
@allure.story("Empty fields") 
def test_login_with_empty_fields(driver):
    with allure.step("Open page"):
        page = LoginPage(driver)
        page.open()
    with allure.step("Check login"):
        page.login("", "")
        assert page.get_error_message()

@allure.feature("Page login")
@allure.story("Glitch user") 
def test_login_performance_glitch_user(driver):
    with allure.step("Open page"):
        page = LoginPage(driver)
        page.open()
    with allure.step("Check login"):
        page.login("performance_glitch_user", "secret_sauce")
        page.wait_for_url("https://www.saucedemo.com/inventory.html")
        assert page.is_inventory_page_opened()