from selenium.webdriver.support.ui import WebDriverWait  # Импортируем ожидание
from selenium.webdriver.support import expected_conditions as EC  # Импортируем условия ожидания
from selenium.webdriver.common.action_chains import ActionChains  # Импортируем инструмент для перетаскивания элементов

class BasePage:  # Базовый класс страницы
    def __init__(self, driver):  # Инициализация класса
        self.driver = driver  # Сохраняем браузер
        self.wait = WebDriverWait(driver, 10)  # Ждём до 10 секунд

    def open_page(self, url):
        self.driver.get(url)  # Открываем страницу

    def get_current_url(self):
        return self.driver.current_url  # Получаем адрес страницы

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))  # Ждём видимости элемента

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)  # Находим несколько элементов

    def find_nested_element(self, parent_locator, child_locator):
        element = self.find_element(parent_locator)  # Находим родительский элемент
        return element.find_element(*child_locator)  # Находим вложенный элемент

    def wait_for_text_in_elements(self, locator, expected_text):
        expected_text = str(expected_text).strip()
        wait = WebDriverWait(self.driver, 10, poll_frequency=0.1)
        return wait.until(lambda driver: expected_text in [
            element.get_attribute("textContent").strip()
            for element in self.find_elements(locator)
        ])  # Ждём появления нужного текста среди элементов

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))  # Ждём кликабельности элемента

        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script("arguments[0].click();", element)  # Используем JavaScript для клика в Firefox
        else:
            element.click()  # Обычный клик в Chrome

    def drag_and_drop_element(self, source_locator, target_locator):
        ingredient = self.find_element(source_locator)  # Находим перетаскиваемый элемент
        target = self.find_element(target_locator)  # Находим целевой элемент

        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script("""
                const ingredient = arguments[0];
                const target = arguments[1];
                const dataTransfer = new DataTransfer();

                ingredient.dispatchEvent(new DragEvent('dragstart', {
                    bubbles: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('dragenter', {
                    bubbles: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('dragover', {
                    bubbles: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('drop', {
                    bubbles: true,
                    dataTransfer: dataTransfer
                }));

                ingredient.dispatchEvent(new DragEvent('dragend', {
                    bubbles: true,
                    dataTransfer: dataTransfer
                }));
            """, ingredient, target)  # Перетаскиваем элемент через JavaScript в Firefox
        else:
            ActionChains(self.driver).drag_and_drop(ingredient, target).perform()  # Перетаскиваем элемент в Chrome

    def get_element_text(self, locator):
        return self.find_element(locator).text  # Получаем текст элемента

