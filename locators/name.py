import time

from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver=webdriver.Chrome(opts)
driver.get("https://www.instagram.com/")
time.sleep(2)

driver.find_element("name","username").send_keys("shivaleela")
time.sleep(2)
driver.find_element("name","password").send_keys("shiv1232")
time.sleep(2)