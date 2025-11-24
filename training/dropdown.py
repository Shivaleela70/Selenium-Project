# from selenium import webdriver
# from selenium.webdriver.support.select import Select
# import time
#
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
#
# driver = webdriver.Chrome(opts)
# driver.get("file:///C:/Users/SHIVALEELA/OneDrive/%EB%AC%B8%EC%84%9C/python/dropdown.html")
# driver.maximize_window()
# time.sleep(2)
# food_dropdown = driver.find_element("xpath","//select[@id='a1']")
# ssd = Select(food_dropdown)
# ssd.select_by_index(4)

########################################################################

# second way to launch browser

# from selenium.webdriver import Chrome,ChromeOptions
# from selenium.webdriver.support.select import Select
# import time
#
# opts = ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = Chrome(opts)
# driver.get("https://www.facebook.com/r.php?entry_point=login%20Sep%2022%2C%201%3A34%20PM")
# time.sleep(2)
#
# day_dropdown= driver.find_element('xpath','//select[@id="day"]')
# ssd = Select(day_dropdown)
# ssd.select_by_index(10)
# time.sleep(2)
# month_dd = driver.find_element('xpath','//select[@id="month"]')
# mdd = Select(month_dd)
# mdd.select_by_value("12")
# time.sleep(2)
# year_dropdown= driver.find_element('xpath','//select[@id="year"]')
# ydd = Select(year_dropdown)
# ydd.select_by_visible_text("1920")
# time.sleep(2)
#

################################################################
# from selenium.webdriver.support.select import Select
# import time
#
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
#
# driver = webdriver.Chrome(opts)
# driver.get("https://www.facebook.com/r.php?entry_point=login")
# driver.maximize_window()
# time.sleep(3)
# day_dropdown = driver.find_element("xpath", "//select[@id='day']")
# ssd = Select(day_dropdown)
# ssd.select_by_index(26)
#
# month_dd = driver.find_element("id", "month")
# ssd = Select(month_dd)
# ssd.select_by_value("7")
#
# year_dd = driver.find_element("id","year")
# ssd = Select(year_dd)
# # select_by_visible_text(arg)  arg--> str
# ssd.select_by_visible_text("1915")
#
# #############################################################
# #multi select dropdown
from selenium import webdriver
# from selenium.webdriver.support.select import Select
# import time
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
#
#
# driver=webdriver.Chrome(opts)
# driver.get("file:///C:/Users/SHIVALEELA/OneDrive/%EB%AC%B8%EC%84%9C/python/dropdown.html")
# desserts_dd = driver.find_element("xpath","//select[@id='a1']")
# time.sleep(2)
# msd = Select(desserts_dd)
# data =msd.options
# for i in data:
#     print(i.text)
# # select By index:
# time.sleep(3)
# msd.select_by_index(4)
# time.sleep(3)
# # select by value
# msd.select_by_value("m2")
# time.sleep(3)
# # select by text:
# msd.select_by_visible_text("Truffle")
# ###deselect the options:
# #deselect_by_index
# time.sleep(3)
# msd.deselect_by_index(4)
# #deselect_by_value
# time.sleep(3)
# msd.deselect_by_value("m2")
# #deselect_by_visible_text
# time.sleep(3)
# msd.deselect_by_visible_text("Truffle")
# time.sleep(3)
# msd.deselect_all()

###########################################
# from selenium.webdriver.support.select import Select
# import time
#
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
#
# driver = webdriver.Chrome(opts)
# driver.get("https://demoapps.qspiders.com/ui/dropdown/multiSelect?sublist=1")
# time.sleep(3)
# dd = driver.find_element("xpath","//select[@id='select-multiple-native']")
# msd = Select(dd)
# time.sleep(3)
# msd.select_by_index(2)
# time.sleep(3)
# msd.select_by_value("SanDisk SSD PLUS 1TB Internal SSD - SATA III 6 Gb/s")
# time.sleep(3)
# driver.find_element("xpath","//button[text()='Add']").click()
# time.sleep(3)
