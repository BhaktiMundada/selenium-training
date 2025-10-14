import time
from selenium import webdriver
driver = webdriver.Firefox()
driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)
driver.find_element("class name","ico-register").click()
time.sleep(2)
driver.find_element("class name","ico-login").click()
time.sleep(2)
driver.find_element("class name","ico-cart").click()
time.sleep(2)


