import allure  # Импортируем Allure
from pages.main_page import MainPage  # Импортируем главную страницу
from pages.feed_page import FeedPage  # Импортируем страницу ленты заказов
from pages.login_page import LoginPage  # Импортируем страницу входа
from helpers.urls import BASE_URL  # Импортируем адрес сайта
from data import TestData  # Импортируем тестовые данные

class TestOrder:  # Класс тестов оформления заказа

    @allure.title("Проверка увеличения счётчика ингредиента")
    def test_add_bun_to_order(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.open_page(BASE_URL + "login")
        login_page.login(TestData.EMAIL, TestData.PASSWORD)
        initial_counter = int(main_page.get_ingredient_counter())
        main_page.add_bun_to_order()
        updated_counter = int(main_page.get_ingredient_counter())
        assert updated_counter == initial_counter + 2  # Проверяем увеличение счётчика на две единицы

    @allure.title("Проверка оформления заказа")
    def test_create_order(self, driver):  # Проверяем оформление заказа
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        order_number = main_page.create_order(login_page)  # Создаём заказ и получаем его номер

        assert order_number  # Проверяем, что номер заказа получен

    @allure.title("Проверка появления заказа в разделе «В работе»")
    def test_order_in_progress(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        order_number = main_page.create_order(login_page)  # Создаём заказ и получаем его номер
        feed_page.open_page(BASE_URL + "feed")  # Открываем ленту заказов

        assert feed_page.wait_for_order_in_progress(order_number)  # Проверяем появление заказа в работе

    @allure.title("Проверка увеличения общего количества заказов")
    def test_total_orders_count(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        feed_page.open_page(BASE_URL + "feed")  # Открываем ленту и получаем начальные значения счётчиков
        initial_total, initial_today = feed_page.get_initial_counters()

        main_page.create_order(login_page)  # Создаём заказ
        feed_page.open_page(BASE_URL + "feed")  # Открываем ленту заказов
        feed_page.wait_for_total_orders_count(initial_total + 1)  # Ждём обновления общего количества заказов

        assert int(feed_page.get_total_orders_count()) == initial_total + 1  # Проверяем увеличение общего количества заказов

    @allure.title("Проверка увеличения количества заказов за сегодня")
    def test_today_orders_count(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        feed_page.open_page(BASE_URL + "feed")  # Открываем ленту и получаем начальные значения счётчиков
        initial_total, initial_today = feed_page.get_initial_counters()

        main_page.create_order(login_page)  # Создаём заказ
        feed_page.open_page(BASE_URL + "feed")  # Открываем ленту заказов
        feed_page.wait_for_today_orders_count(initial_today + 1)  # Ждём обновления количества заказов за сегодня

        assert int(feed_page.get_today_orders_count()) == initial_today + 1  # Проверяем увеличение количества заказов за сегодня
