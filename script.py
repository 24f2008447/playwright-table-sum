from playwright.sync_api import sync_playwright

urls = [
    "https://sanand0.github.io/tdsdata/js_table/?seed=56",
    "https://sanand0.github.io/tdsdata/js_table/?seed=57",
    "https://sanand0.github.io/tdsdata/js_table/?seed=58",
    "https://sanand0.github.io/tdsdata/js_table/?seed=59",
    "https://sanand0.github.io/tdsdata/js_table/?seed=60",
    "https://sanand0.github.io/tdsdata/js_table/?seed=61",
    "https://sanand0.github.io/tdsdata/js_table/?seed=62",
    "https://sanand0.github.io/tdsdata/js_table/?seed=63",
    "https://sanand0.github.io/tdsdata/js_table/?seed=64",
    "https://sanand0.github.io/tdsdata/js_table/?seed=65",
]

grand_total = 0

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for url in urls:
        page.goto(url)
        page.wait_for_selector("table")

        values = page.locator("td").all_inner_texts()

        page_sum = 0
        for v in values:
            try:
                page_sum += float(v.strip())
            except:
                pass

        print(f"{url} → {page_sum}")
        grand_total += page_sum

    browser.close()

print("\nFINAL TOTAL:", grand_total)