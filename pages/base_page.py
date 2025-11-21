from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    def __init__(self, driver, timeout = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        
    def send_keys(self, locator, text):
        elem = self.find_element(locator)
        self.driver.execute_script("arguments[0].value='';", elem)
        actions = ActionChains(self.driver)
        actions.move_to_element(elem).click().perform()
        for char in str(text):
            actions.send_keys(char).perform()
    
    def is_element_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_element(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))

    def get_text(self, locator):
        return self.find_element(locator).text.strip()
    