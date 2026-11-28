from playwright.sync_api import sync_playwright

def login_to_site():
    with sync_playwright() as p:
        # Launch the browser
        browser = p.chromium.launch(headless=False)  # Set headless=True if you don't need to see the browser UI
        page = browser.new_page()

        # Navigate to the site
        page.goto("https://your-website-url.com")  # Replace with the actual URL of the site

        # Wait for the username field to be visible
        page.wait_for_selector('#txtUsername')

        # Fill in the username and password
        page.fill('#txtUsername', 'your-username')  # Replace 'your-username' with the actual username
        page.fill('#txtPassword', 'your-password')  # Replace 'your-password' with the actual password

        # Click the login button
        page.click('#btnLogin')

        # Optionally, wait for some post-login navigation or content to load
        page.wait_for_selector('#some-post-login-selector')  # Replace with a selector visible after login

        # You can print the current URL to check if login was successful
        print(page.url)

        # Close the browser
        browser.close()

if __name__ == "__main__":
    login_to_site()