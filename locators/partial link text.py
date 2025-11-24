import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver= webdriver.ChromeOptions()
driver.get("https://www.myntra.com/")
time.sleep(20)
