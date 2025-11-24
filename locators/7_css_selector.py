import time
#from selenium import webdriver
# opts =webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver =webdriver.Chrome(opts)
#
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
# driver.find_element('css selector','input[id="user-name"]').send_keys('standard_user')
# time.sleep(2)
# driver.find_element('css selector','input[placeholder="Password"]').send_keys('secret_sauce')
# time.sleep(2)
#
# driver.find_element('css selector','input[type="submit"]').click()

##################################################################################################


from selenium import webdriver
opts =webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver =webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

driver.find_element('css selector','input[name="firstname"]').send_keys('shiv')
time.sleep(2)
driver.find_element('css selector','input[name="lastname"]').send_keys('leela')
time.sleep(2)
driver.find_element('css selector','input[name="reg_email__"]').send_keys('shivaleela123@gmail.com')
time.sleep(2)
driver.find_element('css selector','input[name="reg_passwd__"]').send_keys('54trrtrfwe4er')