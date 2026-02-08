from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from pytest import ExitCode

driver = webdriver.Chrome()
driver.get("http://practice.automationtesting.in/")
# driver.implicitly_wait(2)
driver.maximize_window()
# Переход на вкладку Shop
# shop_tab= driver.find_element(By.LINK_TEXT,"Shop") #shop_tab= driver.find_element_by_id("menu-item-40") shop_tab.click()
# СОРТИРОВКА
# selector_element = driver.find_element(By.CSS_SELECTOR, "select.orderby")
# select = Select(selector_element)
# selected_option = select.first_selected_option
# default_value = selected_option.get_attribute("value")
#  Проверка (например, ожидаем, что по умолчанию 'Default sorting')
# assert default_value == "Default sorting", f"Ожидалось 'Default sorting', но выбрано {default_value}"
#  Выбираем сортировку "от большей к меньшей" по значению (value)
# select.select_by_value("price-desc")
# assert sort == "menu_order"
# sort.click()
# desc = driver.find_element_by_css_selector("[value='price-desc']").click()

#     ОТОБРАЖЕНИЕ, Скидка Товара. Открытие книги "Android Quick Start Guide"
# driver.get("http://practice.automationtesting.in/")
# my_account_menu = driver.find_element(By.LINK_TEXT,"My Account").click()
# user_name_field= driver.find_element(By.ID,"username").send_keys("test@email.com")
# password_field = driver.find_element(By.ID,"password").send_keys("HardPassword123!@#!@#")
# login_btn = driver.find_element(By.NAME,"login").click()
# Отображение страницы товара Переход на вкладку Shop
# shop_tab = driver.find_element(By.ID,"menu-item-40").click()
# android_quick_start_book = driver.find_element(By.CSS_SELECTOR,".post-169 h3") #android_quick_start_book = driver.find_element_by_css_selector(".post-169 #android_quick_start_book = driver.find_element_by_css_selector("img[title="Android android_quick_start_book.click()
# Получение значения новой и старой цены
# book_old_price = driver.find_element(By.CSS_SELECTOR, ".price > del span")
# book_old_price_text = book_old_price.text
# book_new_price = driver.find_element(By.CSS_SELECTOR,".price > ins > span")
# book_new_price_text = book_new_price.text
# Проверка значений цен
# assert book_old_price_text == "2600.00"
# assert book_new_price_text == "450.00"
# Явное ожидание для обложки книги
# book_cover = WebDriverWait (driver, 10).until(
#     EC.element_to_be_clickable((By.CSS_SELECTOR, "images")))
# book_cover.click()
# Явное ожидание для кнопки закрытия обложки книги в режиме предпросмотра
# book_cover_close = WebDriverWait (driver, 10).until(
#     EC.element_to_be_clickable((By.CSS_SELECTOR, ".pp_close")))
# book_cover_close.click()
# driver.quit()

#  ПРОВЕРКА цены в корзине
# my_account_menu = driver.find_element(By.LINK_TEXT,"My Account").click()
# user_name_field= driver.find_element(By.ID,"username").send_keys("test@email.com")
# password_field = driver.find_element(By.ID,"password").send_keys("HardPassword123!@#!@#")
# login_btn = driver.find_element(By.NAME,"login").click()
# Отображение страницы товара Переход на вкладку Shop
# shop_tab = driver.find_element(By.ID,"menu-item-40").click()
# element = driver.find_element(By.CSS_SELECTOR, 'a[data-product_id="182"]').click()
# cart_element = driver.find_element(By.CLASS_NAME, "cartcontents")
# cart_element_text = cart_element.text
# # assert cart_element_text == "1 item"
# cart_element.click()
# subtotal = WebDriverWait(driver,10).until(
#     EC.
#   РАБОТА в Корзине
# shop_tab = driver.find_element(By.ID,"menu-item-40").click()
# driver.execute_script("window.scrollBy(0, 300);")
# book1 = driver.find_element(By.CSS_SELECTOR,'a[data-product_id="182"]').click()
# time.sleep(3)
# book2 = driver.find_element(By.CSS_SELECTOR,'a[data-product_id="180"]').click()
# time.sleep(3)
# cart_element = driver.find_element(By.CLASS_NAME,"cartcontents").click()
# #time.sleep(3)
# #udalenie = driver.find_element(By.CSS_SELECTOR,'a.remove[data-product_id="182"]').click()
# time.sleep(3)
# #undo_link = driver.find_element(By.PARTIAL_LINK_TEXT,"Undo").click()
# # Находим элемент
# quantity_input = driver.find_element(By.CSS_SELECTOR,'input[title="Qty"]')
# # Очищаем старое значение и вводим новое
# quantity_input.clear()
# quantity_input.send_keys("3")
# update_button = driver.find_element(By.CSS_SELECTOR,'input[name="update_cart"]').click()
# time.sleep(3)
# apply_button = driver.find_element(By.CSS_SELECTOR,'input[name="apply_coupon"]').click()

#    ПОКУПКА Товара

shop_tab = driver.find_element(By.ID,"menu-item-40").click()
driver.execute_script("window.scrollBy(0, 300);")
book1 = driver.find_element(By.CSS_SELECTOR,'a[data-product_id="182"]').click()
cart_element = driver.find_element(By.CLASS_NAME,"cartcontents").click()
some_element = WebDriverWait(driver,5).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, ".checkout-button"), )).click()
# proceed = driver.find_element(By.CSS_SELECTOR, ".checkout-button").click()
