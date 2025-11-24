#import time
#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver =webdriver.Chrome(opts)

#driver.get("https://www.saucedemo.com/")
#time.sleep(2)

#driver.find_element("id","user-name").send_keys("standard_user")
#time.sleep(2)
#driver.find_element("id","password").send_keys("secret_sauce")
#time.sleep(2)
#driver.find_element("id","login-button").click()
#time.sleep(2)
#driver.find_element("id","react-burger-menu-btn").click()
#time.sleep(2)
#driver.find_element("id","logout_sidebar_link").click()
#time.sleep(2)


#################################################################################
#eg2

import time
from selenium import webdriver
from selenium.webdriver import Keys

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver=webdriver.Chrome(opts)

driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)

driver.find_element("id","name").send_keys("shiv")
time.sleep(2)
driver.find_element("id","email").send_keys("shiv123456@gmail.com")
time.sleep(2)
driver.find_element("id","phone").send_keys("shiv123456")
time.sleep(2)
driver.find_element("id","textarea").send_keys("gradatute")
time.sleep(2)
driver.find_element("id","female").click()
time.sleep(2)
driver.find_element("id","sunday").click()