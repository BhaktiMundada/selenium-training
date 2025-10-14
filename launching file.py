import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)


##launch the application
driver.get('https://www.myntra.com')
time.sleep(2)

##maximize window
driver.maximize_window()
time.sleep(2)

# ###minimize window
#driver.minimize_window()

## to go back
driver.back()
time.sleep(2)

##to go forward
driver.forward()
time.sleep(2)

##to refresh
driver.refresh()
time.sleep(2)

##fullscreenwindow
driver.fullscreen_window()
time.sleep(2)

##
print(driver.current_url)
print(driver.title)
print(driver.name)

##take screenshots
driver.save_screenshot('myntra_ss.png')
driver.save_screenshot(r'')

##close the browser
driver.close()