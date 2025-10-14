

# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
# from selenium.webdriver.support.wait import WebDriverWait
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# wait_obj=WebDriverWait(driver,30)
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\demo.html')
# wait_obj.until(expected_conditions.visibility_of_element_located(('xpath','//div[contains(text(),"FirstName")]')))
# driver.find_element('xpath','input[@name="fname"]').send_keys("Bhakti")
# driver.find_element('xpath','input[@name="lname"]').send_keys("Agiwal")


###################################################################

# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
# time.sleep(2)
# alert_obj=driver.switch_to.alert
# alert_obj.accept()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
# time.sleep(2)
# alert_obj.dismiss()

#############################################################################3
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Simple Alert"]').click()
# time.sleep(2)
# alert_obj=driver.switch_to.alert
# alert_obj.accept()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Simple Alert"]').click()
# time.sleep(2)
# alert_obj.dismiss()

###############################################################################
import time
from selenium import webdriver
from selenium.webdriver import ActionChains

from selenium_notes.actionchains_ import ac_obj

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)
driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
time.sleep(2)
alert_obj=driver.switch_to.alert
alert_obj.accept()
time.sleep(2)

driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
time.sleep(2)
alert_obj.dismiss()

########################################################################################
##window_handles



# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Google+"]').click()
# time.sleep(2)
# handles=driver.window_handles
# print(handles)
# driver.switch_to.window(handles[1])
# time.sleep(2)
# driver.find_element('xpath','//input[@placeholder="Search blog"]').send_keys("Google pixel 10")
# time.sleep(2)
# driver.switch_to.window(handles[0])
# time.sleep(2)
# driver.find_element('xpath','//input[@placeholder="Search blog"]').send_keys("Google pixel 10")
# time.sleep(2)






