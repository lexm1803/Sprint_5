from selenium.webdriver.common.by import By

class CreatingAnAd:

   TITLE_AD = (By.XPATH, '//h1[normalize-space()="Новое объявление"]')
   AD_NAME_FIELD = (By.XPATH, '//input[@name="name"]')
   CATEGORY_PRODUCT = (By.XPATH, '//input[@name="category"]/following-sibling::button')
   CATEGORY_SELECTION = (By.XPATH, '//input[@name="category"]/following-sibling::button')
   CATEGORY_BOOK = (By.XPATH, '//div[contains(@class, "dropDownMenu")]//button[span[text()="Книги"]]')
   CITYS = (By.XPATH, '//input[@name="city"]/following-sibling::button')
   CITY_MOSKOW = (By.XPATH, '//button[span[text()="Москва"]]')
   PRODUCT_IS_NEW = (By.XPATH, '//input[@name="condition" and @value="Новый"]')
   PRODUCT_USED = (By.XPATH, '//label[text()="Б/У"]')
   PRODUCT_DESCRIPTION = (By.XPATH, '//textarea[@name="description"]')
   PRODUCT_PRICE = (By.XPATH, '//input[@name="price"]')
   PRODUCT_PUBLICATION = (By.XPATH, '//button[normalize-space()="Опубликовать"]')
   