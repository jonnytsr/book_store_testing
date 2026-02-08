from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome ()
driver.get("http://practice.automationtesting.in/")
driver.implicitly_wait(5)
driver.maximize_window()
# Регистрация аккаунта
# myacc = driver.find_element(By.ID,"menu-item-50").click()
# regemail = driver.find_element(By.ID,"reg_email").send_keys("test@email.com")
# regpass = driver.find_element(By.ID,"reg_password").send_keys("HardPassword123!@#!@#")
# registr = driver.find_element(By.CLASS_NAME,"woocomerce-FormRow.form-row").click()
# Логин
my_account_menu = driver.find_element(By.LINK_TEXT,"My Account").click()
user_name_field= driver.find_element(By.ID,"username").send_keys("test@email.com")
password_field = driver.find_element(By.ID,"password").send_keys("HardPassword123!@#!@#")
login_btn = driver.find_element(By.NAME,"login").click()

# logout = driver.find_element(By.XPATH,'//a[contains(text(), "Logout")]')
# logout_text = logout.text
# assert logout_text == "Logout"

#
# driver.get("http://practice.automationtesting.in/")
# my_account_menu = driver.find_element(By.LINK_TEXT,"My Account").click()
# user_name_field= driver.find_element(By.ID,"username").send_keys("test@email.com")
# password_field = driver.find_element(By.ID,"password").send_keys("HardPassword123!@#!@#")
# login_btn = driver.find_element(By.NAME,"login").click()
# Отображение страницы товара Переход на вкладку Shop
# shop_tab = driver.find_element(By.ID,"menu-item-40").click()
# html5 = driver.find_element(By.CSS_SELECTOR,".post-181 h3").click()
# html5_forms = driver.find_element(By.CLASS_NAME,"product_title.entry-title")
# html5_forms_text = html5_forms.text
# assert html5_forms_text == "HTML5 Forms"

# Переход на вкладку Shop
shop_tab = driver.find_element(By.ID,"menu-item-40").click()
htmlrazdel = driver.find_element(By.CLASS_NAME,"cat-item.cat-item-19").click()
products = driver.find_elements(By.CSS_SELECTOR, "ul.products li")
if len(products) == 3:
    print("Тест пройден: отображается 3 товара в категории HTML")