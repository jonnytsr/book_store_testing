from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome ()
driver.get("http://practice.automationtesting.in/")
driver.implicitly_wait(5)
driver.maximize_window()
# Скролим
driver.execute_script("window.scrollBy(0, 600);")
rubybook = driver.find_element(By.CSS_SELECTOR,".post-160 h3").click()
driver.execute_script("window.scrollBy(0, 400);")
reviews = driver.find_element(By.CLASS_NAME,"reviews_tab").click()
star = driver.find_element(By.CLASS_NAME,"star-5").click()
coment = driver.find_element(By.ID,"comment").send_keys("Nice book!")
inpname = driver.find_element(By.ID,"author").send_keys("John")
mail = driver.find_element(By.ID,"email").send_keys("tester1@gmail.com")
sub = driver.find_element(By.CLASS_NAME,"form-submit").click()