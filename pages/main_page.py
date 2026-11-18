from selenium.webdriver.support import expected_conditions as EC  # Импортируем условия ожидания
from pages.base_page import BasePage  # Импортируем базовый класс страницы
from pages.login_page import LoginPage  # Импортируем страницу входа
from locators import MainPageLocators  # Импортируем локаторы главной страницы
from data import TestData  # Импортируем тестовые данные
from helpers.urls import BASE_URL  # Импортируем адрес сайта

class MainPage(BasePage):  # Класс главной страницы
    def open(self, url):
        self.open_page(url)  # Открываем страницу

    def open_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)  # Переходим в конструктор

    def open_ingredient_details(self):
        self.click_element(MainPageLocators.BURGER_INGREDIENT)  # Открываем окно с деталями ингредиента

    def close_ingredient_details(self):
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)  # Закрываем окно с деталями ингредиента

    def get_ingredient_details_title(self):
        return self.get_element_text(MainPageLocators.INGREDIENT_MODAL_TITLE)  # Получаем заголовок окна

    def get_order_number(self):
        self.wait.until(lambda driver: self.find_element(MainPageLocators.ORDER_NUMBER).text != "9999")  # Ждём появления настоящего номера заказа

        return self.get_element_text(MainPageLocators.ORDER_NUMBER)  # Получаем номер заказа

    def is_ingredient_modal_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL_TITLE))  # Проверяем, что окно закрылось

    def get_ingredient_counter(self):
        counter = self.find_nested_element(MainPageLocators.BURGER_INGREDIENT, MainPageLocators.INGREDIENT_COUNTER)  # Ищем счётчик внутри карточки
        return counter.text  # Возвращаем значение счётчика

    def add_bun_to_order(self):
        self.drag_and_drop_element(MainPageLocators.BURGER_INGREDIENT, MainPageLocators.BUN_TOP)  # Перетаскиваем булочку в конструктор

    def click_order_button(self):
        self.click_element(MainPageLocators.ORDER_BUTTON)  # Нажимаем кнопку оформления заказа

    def create_order(self, login_page):
        self.open_page(BASE_URL + "login")  # Открываем страницу входа
        login_page.login(TestData.EMAIL, TestData.PASSWORD)  # Авторизуемся на сайте
        self.add_bun_to_order()  # Добавляем булочку в заказ
        self.click_order_button()  # Оформляем заказ

        order_number = self.get_order_number()  # Получаем номер заказа
        self.close_ingredient_details()  # Закрываем окно с деталями ингредиента

        return order_number  # Возвращаем номер заказа

