# import pytest
#
# @pytest.fixture()
#
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Morning")
#
# def test_login(greet):
#     print("Login Sucessfully")
# def test_logout(greet):
#     print("Logout Sucessfully")


############################################################
# import pytest
#
# @pytest.fixture(autouse=True)
#
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Morning")
#
# def test_login():
#     print("Login Sucessfully")
# def test_logout():
#     print("Logout Sucessfully")




import pytest
from selenium import webdriver

@pytest.mark.skip
def test_login():
    print("login executing")
def test_signup():
    print("signup executing")

@pytest.mark.skip
def test_logout():
    print("logout executing")