##absolute xpath eg
import driver

#import time
#from selenium import webdriver
#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach",True)
#driver = webdriver.Chrome(opts)
#driver.get('https://www.saucedemo.com/')
#time.sleep(2)
#driver.find_element("xpath","html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input").send_keys('standard_user')
#time.sleep(2)
#driver.find_element("xpath","html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input").send_keys('secret_sauce')
#time.sleep(2)
#driver.find_element("xpath","html/body/div/div/div[2]/div[1]/div/div/form/input").click()



##relative xpath eg
### attributes : //tagname[@attr_name='attr_value']
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
# driver.find_element("xpath",'//input[@id="user-name"]').send_keys('standard_user')
# time.sleep(2)
# driver.find_element("xpath",'//input[@id="password"]').send_keys('secret_sauce')
# time.sleep(2)
# driver.find_element("xpath",'//input[@id="login-button"]').click()
# time.sleep(2)
# driver.find_element("xpath",'//button[@id="react-burger-menu-btn"]').click()
# time.sleep(2)
# driver.find_element("xpath",'//a[@id="logout_sidebar_link"]').click()

##################################################################################
#e.g.3

#import time
#from selenium import webdriver
#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach",True)
#driver = webdriver.Chrome(opts)
#driver.get('https://www.flipkart.com/')
#time.sleep(2)
#driver.find_element("xpath",'//span[text()="Mobiles & Tablets"]').click()
#time.sleep(2)
#driver.find_element("xpath",'//a[text()="Flights"]').click()
#time.sleep(2)
#driver.find_element("xpath",'//a[text()="Login"]').click()
#time.sleep(2)

####################################################################
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.malabargoldanddiamonds.com/')
# time.sleep(2)
# driver.find_element("xpath",'//a[contains (text(),"Uncut Diamond")]').click()
# time.sleep(2)
# driver.find_element("xpath",'//a[contains (text(),"Silver")]').click()
# time.sleep(2)
# driver.find_element("xpath",'//a[contains (text(),"jewellery")]').click()

###########################################################################################
#depedent ,independent xpath e.g.

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.iforex.in/tools/live-rates')
# time.sleep(2)
# gold_sellprice = driver.find_element("xpath",'(//div[text()="Gold"]/../..//span)[2]')
# print(f'' sell price of Gold is {})
#driver.find_element("xpath",'//a[contains (text(),"Silver")]').click()

###########################################################################################################
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.tradingview.com/')
# time.sleep(2)
# driver.find_element("xpath",'//span[text()="Search"]').click()
# time.sleep(2)
# driver.find_element("xpath",'//input[@name="query"]').send_keys('Tatamotors')
# time.sleep(2)
# driver.find_element("xpath",'(//button[@aria-label="Search"])[3]').click()
# time.sleep(2)
# tatamotors= driver.find_element("xpath",'//span[text()="TATAMOTORS"]/../../..//span[@class="priceWrapper-qWcO4bp9"]')
# print(tatamotors.text)

##################################################################################################
#to handle calender
import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)
driver.get('https://www.makemytrip.com/flights/')
driver.maximize_window()
time.sleep(2)
driver.find_element("xpath",'//span[@class="commonModal__close"]').click()
time.sleep(2)
driver.find_element("xpath",'//span[text()="Departure"]').click()
time.sleep(2)
def select_date(month,date):
    while True:
        try:
                driver.find_element('xpath', f'//div[text()="{month}"]/../..//p[text()="{date}"]').click()
                break
        except:
            driver.find_element('xpath', '//span[@aria-label="Next Month"]').click()
select_date('April 2026', 20)