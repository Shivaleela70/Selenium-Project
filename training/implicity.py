import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver= webdriver.ChromeOptions()
driver.get("")
driver.implicity_wait(10)
time.sleep(2)
driver.find_element('xpath','//div[@id="fromcity_chosen"]').click()

data =driver.find_elements('xpath','//li[@class="active-result"]')
print(len(data))
for i in data:
    print(i.text)