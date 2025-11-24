#import time

#from selenium import webdriver
#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver =webdriver.Chrome(opts)

#driver.get("https://www.instagram.com/")
#time.sleep(3)

#driver.find_element("name","username").send_keys("shiv@123")
#time.sleep(2)
#driver.find_element("name","password").send_keys("sfgrhgyg")
#time.sleep(2)


###########################################################################################
#import time

#from selenium import webdriver
#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver =webdriver.Chrome(opts)

#driver.get("https://www.facebook.com/r.php?entry_point=login%20Sep%2022%2C%201%3A34%20PM")
#time.sleep(2)

#driver.find_element("name","firstname").send_keys("bunny")
#time.sleep(2)
#driver.find_element("name","lastname").send_keys("charan")
#time.sleep(2)
#driver.find_element("name","sex").click()
#time.sleep(2)
#driver.find_element("name","reg_email__").send_keys("bunny@gmail.com")
#time.sleep(2)
#driver.find_element("name","reg_passwd__").send_keys("bunnycharan")
#time.sleep(2)

#################################################################################

import time

from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver =webdriver.Chrome(opts)

driver.get(r'file:///C:/Users/SHIVALEELA/Downloads/css_selector.html')
time.sleep(2)

driver.find_element('name', 'fname').send_keys('neha')
time.sleep(1)
driver.find_element('name', 'fname').send_keys('Sony')
time.sleep(1)
driver.find_element('name', 'fname').send_keys('Vicky')

## ALl the above data will be filled in the first textbox
