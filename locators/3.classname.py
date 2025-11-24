import time

#from selenium import webdriver

#opts=webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver=webdriver.Chrome(opts)

#driver.get('https://demowebshop.tricentis.com/')
#time.sleep(1)

#driver.find_element('class name', 'ico-register').click()
#time.sleep(1)
#driver.find_element('class name', 'ico-login').click()
#time.sleep(1)
#driver.find_element('class name', 'ico-cart').click()


#########################################################################
#
# from selenium import webdriver
#
# opts =webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\SHIVALEELA\PycharmProjects\Selenium_Training\files\css_selector.html')
# time.sleep(2)
#
# driver.find_element('class name','first_row').send_keys('shiv')
# time.sleep(2)
# driver.find_element('class name','first_row').send_keys('shiva')
# time.sleep(2)
# driver.find_element('class name','first_row').send_keys('shivaleela')
# time.sleep(2)
#driver.find_element('class name','first_row').send_keys('shivani')
#time.sleep(2)

##########################################################################

from selenium import webdriver

opts =webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome()
driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)
driver.find_element('class name','inputtext._58mg._5dba._2ph-').send_keys('shivleela')
time.sleep(2)