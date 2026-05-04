
import pytest
from playwright.sync_api import Page, expect
import json

def get_json_data():    
    with open("./test_data/data.json") as f:
        data = json.load(f)
    return [(e["username"], e["password"]) for e in data]
    
@pytest.mark.parametrize( "username,password",get_json_data())
def test_example(page: Page,username,password) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")
    expect(page.locator("h6")).to_have_text("Dashboard")