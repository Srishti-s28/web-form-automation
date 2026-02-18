Web Form Automation with Selenium

>>> Overview

This project demonstrates a small browser automation script using Selenium in Python.
It interacts with a demo web form, fills various input fields, and submits the form.
The automation simulates realistic typing and delays so you can see the process in action.

> Demo form used: Selenium Web Form

>>> Features:

1. Opens Chrome automatically

2. Fills multiple input fields: Text input, Password, Textarea, Dropdown (select & datalist), File input, Checkbox, Radio button, Color picker, Date picker (auto-fills today’s date), Range slider

3. Submits the form

> Optional slow typing & delays for visual effect

> Handles dynamic elements and common exceptions

>>> Prerequisites

1. Python 3.8+

2. Chrome browser installed

3. ChromeDriver compatible with your Chrome version

4. pip package manager

>>> Installation

1. Clone the repo (or download the folder):

git clone <your-repo-url>
cd instamo-form-automation

2. Create a virtual environment:

python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate    # Windows

3. Install dependencies:

pip install -r requirements.txt

4. Setup

Make sure you have a file to test file upload, e.g.: /Users/srishti/Desktop/demo_file.txt

Update the path in form_automation.py if different.

5. Usage

Run the automation script: python main.py

You will see Chrome open, the form being filled field by field slowly, and then submitted.
The script prints Form submitted successfully! when done.

>>> Notes

The script intentionally runs slowly to make the automation visible.

Date picker auto-fills today’s date.

Range slider moves dynamically (e.g., 5 → 7 → 10).

Adjust delays in form_automation.py if you want faster or slower execution.

>>> Project Structure
instamo/
    main.py              # Entry point to run automation
    form_automation.py   # Contains FormAutomation class
    requirements.txt     # Python dependencies
    demo_file.txt        # Example file for upload

>>> Dependencies

selenium==4.40.0