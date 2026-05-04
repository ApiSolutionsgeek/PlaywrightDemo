from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Launch the browser (headless=False lets you see the browser window)
    browser = p.chromium.launch(headless=False)

    # Create a new page
    page = browser.new_page()

    # Navigate to the URL
    page.goto("https://www.google.com")

    # Get and print the title
    title = page.title()
    print(f"The page title is: {title}")

    # Close the browser
    browser.close()
