import allure  # Импортируем Allure
from pages.main_page import MainPage  # Импортируем главную страницу
from pages.login_page import LoginPage  # Импортируем страницу входа
from pages.feed_page import FeedPage  # Импортируем страницу ленты заказов
from helpers.urls import BASE_URL  # Импортируем адрес сайта
from data import TestData  # Импортируем тестовые данные

def create_order(driver):  # Функция для создания заказа и получения начальных значений счётчиков
    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    feed_page = FeedPage(driver)

    feed_page.open_page(BASE_URL + "feed")  # Открываем ленту и запоминаем начальную статистику заказов
    initial_total = int(feed_page.get_total_orders_count())
    initial_today = int(feed_page.get_today_orders_count())

    main_page.open_page(BASE_URL + "login")  # Авторизуемся и оформляем заказ
    login_page.login(TestData.EMAIL, TestData.PASSWORD)
    main_page.add_bun_to_order()
    main_page.click_order_button()

    order_number = main_page.get_order_number()  # Получаем номер заказа и закрываем окно с деталями ингредиента
    main_page.close_ingredient_details()

    return main_page, feed_page, order_number, initial_total, initial_today


@allure.title("Проверка увеличения счётчика ингредиента")
def test_add_bun_to_order(driver):  # Функция для проверки увеличения счётчиков ингридиентов при добавлении булочки в заказ
    main_page = MainPage(driver)
    login_page = LoginPage(driver)

    main_page.open_page(BASE_URL + "login")  # Авторизуемся на сайте
    login_page.login(TestData.EMAIL, TestData.PASSWORD)

    initial_counter = int(main_page.get_ingredient_counter())  # Добавляем булочку и проверяем увеличение счётчика
    main_page.add_bun_to_order()
    updated_counter = int(main_page.get_ingredient_counter())

    assert updated_counter == initial_counter + 2

@allure.title("Проверка оформления заказа")
def test_create_order(driver):  # Функция для проверки оформления заказа
    main_page, feed_page, order_number, initial_total, initial_today = create_order(driver)  # Создаём заказ

    assert order_number


@allure.title("Проверка появления заказа в разделе «В работе»")
def test_order_in_progress(driver):  # Функция для проверки появления заказа в разделе в работе
    main_page, feed_page, order_number, initial_total, initial_today = create_order(driver)  # Создаём заказ и открываем ленту
    feed_page.open_feed()

    assert feed_page.wait_for_order_in_progress(order_number)


@allure.title("Проверка увеличения общего количества заказов")
def test_total_orders_count(driver):  # Функция для проверки увеличения общего количества заказов
    main_page, feed_page, order_number, initial_total, initial_today = create_order(driver)  # Создаём заказ и открываем ленту
    feed_page.open_feed()

    feed_page.wait_for_total_orders_count(initial_total + 1)  # Ждём обновления общего количества заказов

    assert int(feed_page.get_total_orders_count()) == initial_total + 1


@allure.title("Проверка увеличения количества заказов за сегодня")
def test_today_orders_count(driver):  # Функция для проверки увеличения количества заказов за сегодня
    main_page, feed_page, order_number, initial_total, initial_today = create_order(driver)  # Создаём заказ и открываем ленту
    feed_page.open_feed()
    feed_page.wait_for_today_orders_count(initial_today + 1)  # Ждём обновления количества заказов за сегодня

    assert int(feed_page.get_today_orders_count()) == initial_today + 1
