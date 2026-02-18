from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException
from datetime import datetime
import time

class FormAutomation:
    def __init__(self, driver_path=None):
        self.driver = webdriver.Chrome(executable_path=driver_path) if driver_path else webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)  # 10 seconds wait

    def human_pause(self, seconds=1):
        """Pause to simulate human-like interaction."""
        time.sleep(seconds)

    def open_form(self, url="https://www.selenium.dev/selenium/web/web-form.html"):
        self.driver.get(url)
        self.human_pause(2)

    def fill_text_field(self, name, value):
        try:
            element = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            element.clear()
            for char in value:
                element.send_keys(char)
                self.human_pause(0.1)  # typing speed
        except TimeoutException:
            print(f"Timeout: Text field '{name}' not found")

    def fill_textarea(self, name, value):
        try:
            textarea = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            textarea.clear()
            for char in value:
                textarea.send_keys(char)
                self.human_pause(0.05)
        except TimeoutException:
            print(f"Timeout: Textarea '{name}' not found")

    def select_dropdown(self, name, option_text):
        try:
            dropdown = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            for option in dropdown.find_elements(By.TAG_NAME, "option"):
                if option.text.strip() == option_text:
                    option.click()
                    self.human_pause(0.5)
                    break
        except TimeoutException:
            print(f"Timeout: Dropdown '{name}' not found")

    def fill_datalist(self, name, value):
        try:
            datalist = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            datalist.clear()
            datalist.send_keys(value)
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Datalist '{name}' not found")

    def upload_file(self, name, file_path):
        try:
            file_input = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            file_input.send_keys(file_path)
            self.human_pause(1)
        except TimeoutException:
            print(f"Timeout: File input '{name}' not found")

    def click_checkbox(self, name, index=0):
        try:
            checkboxes = self.wait.until(EC.presence_of_all_elements_located((By.NAME, name)))
            checkbox = checkboxes[index]
            if not checkbox.is_selected():
                checkbox.click()
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Checkbox '{name}' not found")

    def click_radio(self, name, index=0):
        try:
            radios = self.wait.until(EC.presence_of_all_elements_located((By.NAME, name)))
            radios[index].click()
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Radio '{name}' not found")

    def pick_color(self, name, color="#ff0000"):
        try:
            color_input = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            self.driver.execute_script(f"arguments[0].value='{color}'", color_input)
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Color input '{name}' not found")

    def pick_date(self, name):
        try:
            date_input = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            today = datetime.now().strftime("%Y-%m-%d")
            self.driver.execute_script(f"arguments[0].value='{today}'", date_input)
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Date picker '{name}' not found")

    def set_range(self, name, value):
        try:
            range_input = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
            current_value = int(range_input.get_attribute("value"))
            action = ActionChains(self.driver)
            steps = value - current_value
            move_pixels = steps * 10  # 10px per step
            action.click_and_hold(range_input).move_by_offset(move_pixels, 0).release().perform()
            self.driver.execute_script(f"arguments[0].value={value}", range_input)
            self.human_pause(0.5)
        except TimeoutException:
            print(f"Timeout: Range input '{name}' not found")

    def submit_form(self):
        try:
            submit_btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
            self.human_pause(1)
            submit_btn.click()
        except TimeoutException:
            print("Timeout: Submit button not clickable")

    def run(self, file_path="/Users/srishti/Desktop/instamo/demo_file.txt"):
        try:
            self.open_form()

            self.fill_text_field("my-text", "Srishti")
            self.fill_text_field("my-password", "Password123")
            self.fill_textarea("my-textarea", "This is a demo automation submission.")
            self.select_dropdown("my-select", "Two")
            self.fill_datalist("my-datalist", "New York")
            self.upload_file("my-file", file_path)
            self.click_checkbox("my-check", 0)      # Checked checkbox
            self.click_checkbox("my-check", 1)      # Default checkbox
            self.click_radio("my-radio", 0)         # Checked radio
            self.click_radio("my-radio", 1)         # Default radio
            self.pick_color("my-colors", "#563d7c")
            self.pick_date("my-date")
            self.set_range("my-range", 7)

            self.human_pause(2)  # pause to watch before submit
            self.submit_form()
            self.human_pause(5)  # keep page visible after submit

            print("Form submitted successfully!")

        finally:
            self.driver.quit()
