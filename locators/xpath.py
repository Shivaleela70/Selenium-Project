import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver= webdriver.ChromeOptions()
driver.get("https://testautomationpractice.blogspot.com/ ")
time.sleep(2)


driver.find_element('xpath', '//input[@id="name"]'.send_keys('rose')

driver.find_element('xpath', '//input[@id="email"]'.send_keys('rose123@gmail.com')
time.sleep(1)
driver.find_element('xpath', '//input[@id="phone"]').send_keys('345678965')