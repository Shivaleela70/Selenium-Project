
import time

from selenium import webdriver
from selenium.webdriver import Keys

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get(r'C:\Users\SHIVALEELA\PycharmProjects\Selenium_Training\files\css_selector.html')
time.sleep(2)

driver.find_element('tag name','input').send_keys('shivaleela')
time.sleep(2)
driver.find_element('tag name','input').send_keys('ganeshi')
time.sleep(2)