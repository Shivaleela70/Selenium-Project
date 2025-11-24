import time

from selenium import webdriver

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

# launch the application
driver = webdriver.Chrome(options)
driver.get('https://www.myntra.com/')
time.sleep(2)

# to maximaze the window
driver.maximize_window()
time.sleep(2)

# to minimaze the window
#driver.minimize_window()
#time.sleep(2)

#to back ward the window
driver.back()
time.sleep(2)

#to forward the window
driver.forward()
time.sleep(2)

