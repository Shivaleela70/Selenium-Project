import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=opts)

# Use local HTML file path
driver.get(r'C:\Users\SHIVALEELA\PycharmProjects\Selenium_Training\files\css_selector.html')
time.sleep(2)

# Locate element by class name or CSS selector
element = driver.find_element("css selector", ".first_row")

# Send keys one by one
element.send_keys('shiv')
time.sleep(2)

element.send_keys('shiva')
time.sleep(2)

element.send_keys('shivaleela')
time.sleep(2)

