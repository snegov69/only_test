from pages.footer_page import FooterPage

def test_footer_elements_exist(driver):
    page = FooterPage(driver)
    page.open()

    assert page.footer_is_visible(), "Footer block is not visible!"

    results = page.elements_exist()
    for name, exists in results.items():
        assert exists, f"Footer element missing: {name}"
