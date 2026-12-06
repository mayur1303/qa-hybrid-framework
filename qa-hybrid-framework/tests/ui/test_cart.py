import pytest

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@pytest.mark.ui
@pytest.mark.smoke
def test_inventory_shows_six_products(inventory_page):
    assert inventory_page.title() == "Products"
    assert inventory_page.item_count() == 6


@pytest.mark.ui
@pytest.mark.regression
def test_add_single_item_to_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.cart_count() == 1


@pytest.mark.ui
@pytest.mark.regression
def test_add_multiple_items_and_verify_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == 2
    inventory_page.open_cart()
    assert sorted(inventory_page.cart_item_names()) == sorted([BACKPACK, BIKE_LIGHT])


@pytest.mark.ui
@pytest.mark.regression
def test_remove_item_from_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_count() == 0


@pytest.mark.ui
@pytest.mark.regression
def test_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by("Price (low to high)")
    prices = inventory_page.item_prices()
    assert prices == sorted(prices)


@pytest.mark.ui
@pytest.mark.regression
def test_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by("Name (Z to A)")
    names = inventory_page.item_names()
    assert names == sorted(names, reverse=True)
