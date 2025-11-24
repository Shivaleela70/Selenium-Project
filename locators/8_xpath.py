#'''Absolute Xpath..........'''
#
# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)
# driver.get(r'C:\Users\SHIVALEELA\PycharmProjects\Selenium_Training\files\css_selector_dup.html')
# time.sleep(1)
#
# driver.find_element('xpath', 'html/body/input[1]').send_keys('susmitha')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/input[2]').send_keys('susmitha@12345')

####################################################################################
## Relative Xpath

import time
# from selenium import webdriver
# opts =webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver =webdriver.Chrome(opts)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# driver.find_element('xpath','//a[@data-group="home"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[@data-group="beauty"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[@data-group="men"]').click()
# time.sleep(2)

################################################################
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver= webdriver.Chrome(opts)
#
# driver.get('https://www.youtube.com/')
# time.sleep(3)
#
# driver.find_element('xpath','//input[@name="search_query"]').send_keys('tejaswini gowda youtube channel')
#
# time.sleep(3)
# driver.find_element('xpath','//button[@title="Search"]').click()
# time.sleep(3)
# driver.find_element('xpath','//a[@id="video-title"]').click()

################################################################################################

# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver= webdriver.Chrome(opts)
#
# driver.get('https://www.saucedemo.com/')
# time.sleep(3)
# driver.find_element('xpath','//input[@id="user-name"]').send_keys("standard_user")
# time.sleep(3)
# driver.find_element('xpath','//input[@placeholder="Password"]').send_keys("secret_sauce")
# time.sleep(3)
# driver.find_element('xpath','//input[@type="submit"]').click()
# time.sleep(3)
# driver.find_element('xpath','//button[@id="react-burger-menu-btn"]').click()
# time.sleep(3)
# driver.find_element('xpath','//a[@id="logout_sidebar_link"]').click()
# time.sleep(3)

#################################################################

# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver= webdriver.Chrome(opts)
#
# driver.get('https://www.flipkart.com/')
# time.sleep(2)
# driver.get('https://www.flipkart.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//span[text()="Mobiles & Tablets"]').click()
# time.sleep(5)
# #

#
# driver.find_element('xpath','//span[text()="Mobiles & Tablets"]').click()
#
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Become a Seller"]').click()
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Start Selling"]').click()
# time.sleep(2)

#####################################################