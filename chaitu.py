from selenium import webdriver
import time
driver=webdriver.Edge()
driver.get("https://www.google.com/")
print("TIME PASSED")
time.sleep(10)
driver.quit()
