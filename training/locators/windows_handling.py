# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# opts.add_argument("--disable-notifications")
#
# driver = webdriver.Chrome(opts)
# ac_obj = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# home = driver.find_element('xpath', '(//a[text()="Home"])[1]')
# ac_obj.move_to_element(home).perform()
# time.sleep(2)
#
# driver.find_element('xpath', '//a[text()="Cups and Mugs"]').click()
# time.sleep(2)
#
# driver.find_element('xpath', '//h4[@class="product-product"]').click()
# time.sleep(2)
#
# handles = driver.window_handles
# print(handles)          ## [parent, child]
#
# ## switch the driver to the child window
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# ## adding the product to the bag
# driver.find_element('xpath', '//div[text()="ADD TO BAG"]').click()
# time.sleep(2)
#
# ## switch back to the parent window
# driver.switch_to.window(handles[0])
# time.sleep(2)
#
# ##
# driver.find_element('xpath', '(//h4[@class="product-product"])[2]').click()
# time.sleep(2)
#
# ## initialize driver object
# handles2 = driver.window_handles
# print(handles2)         ## [parent, child1, child2]
#
# ## switch the driver to the second child
# driver.switch_to.window(handles2[2])
# time.sleep(2)
#
# ## adding the product to the bag
# driver.find_element('xpath', '//div[text()="ADD TO BAG"]').click()
# time.sleep(2)
