# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# footer=driver.find_elements('xpath','//div[@class="footer-menu-wrapper"]//a')
#
# for ele in footer:
#     print(ele.text)
# print(footer[10].text)
#
# for ele in footer[-10::]:
#     print(ele.text)
#
# for ele in footer[7:15:1]:
#     print(ele.text)


##################################################################################
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\demo.html')
# time.sleep(2)
# all_textboxes = driver.find_elements('xpath', '//input[@name="fname"]')
# data_list = ['dark', 'GOT', 'heart beat', 'wednesday', 'breaking bad', 'parizaat', 'arrow', 'peaky blinders', 'demon slayer']
#
# for textbox, data in zip(all_textboxes, data_list):
#     textbox.send_keys(data)