# QA Automation Demo

This project demonstrates QA automation using Python, Pytest, and Playwright.

## Setup

1. Clone this repository:
   ```
   git clone <repository-url>
   cd qa_automation_demo
   ```

2. Create a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Install Playwright browsers:
   ```
   playwright install
   ```

5. To prevent Python from creating .pyc files, set this environment variable:
   ```
   export PYTHONDONTWRITEBYTECODE=1
   ```

## Running Tests

To run all tests:
```
pytest
```

To run UI tests only:
```
pytest tests/test_ui.py
```

To run API tests only:
```
pytest tests/test_api.py
```

### Browser Visibility Options

By default, the tests are configured to run with a visible browser window (headed mode). You can control browser visibility with these options:

**UI Tests (with visible browser - default):**
```
pytest tests/test_ui.py
```

**API Tests (headless mode - recommended):**
```
pytest tests/test_api.py --headless
```

**Run all tests with visible browser:**
```
pytest --headed
```

**Run all tests in headless mode:**
```
pytest --headless
```

**Run tests with a specific browser:**
```
pytest tests/test_ui.py --browser chromium
pytest tests/test_ui.py --browser firefox
pytest tests/test_ui.py --browser webkit
```

**Browser Visibility Control:**
- UI tests: Best run with visible browser (headed mode) for visual verification
- API tests: Best run in headless mode for performance (use `--headless` flag)

**Usage:**
- For UI tests: `pytest tests/test_ui.py` (shows browser)
- For API tests: `pytest tests/test_api.py --headless` (runs headless for better performance)
- For all tests: `pytest` (all tests show browser by default)
- For all tests headless: `pytest --headless` (all tests run headless)

**Test Organization:**
API tests are marked with `@pytest.mark.headless` for identification and organization purposes. To run them in headless mode, use the `--headless` flag manually.

## Project Structure

- `tests/`: Contains all test files
- `page_objects/`: Contains Page Object Model classes
- `config/`: Contains configuration files
  - `config.py`: Contains the Config class with project-wide settings
- `base.py`: Contains the CommonTestBase class
- `api_client.py`: Contains API client wrapper
- `pytest.ini`: Contains pytest configuration, including cache prevention

## Adding New Tests

- For UI tests: Add new methods to the TestUI class in `tests/test_ui.py`
- For API tests: Add new functions to `tests/test_api.py`
- Create new page objects in the `page_objects` directory as needed
- Ensure new test classes inherit from CommonTestBase in `base.py`

## Modifying Configuration

Update the Config class in `config/config.py` to modify project configuration. The config instance is created in the Config class and can be accessed in tests via `self.config` (which is set up in the CommonTestBase class).

## Note on Cache Files

All cache files have been removed from this project. The project is configured to prevent the creation of pytest cache files. The `pytest.ini` file includes the following configuration:

```
cache_dir = /dev/null
```

This setting directs pytest to write cache files to `/dev/null`, effectively preventing their creation.

If you need to remove any cache files that may be created in the future, you can use the following command:

```
find . -type d -name "__pycache__" -exec rm -r {} + && find . -type d -name ".pytest_cache" -exec rm -r {} + && find . -name "*.pyc" -delete
```

Remember to run this command from the project root directory.

## Preventing .pyc File Creation

As mentioned in the setup instructions, you can prevent Python from creating .pyc files by setting the PYTHONDONTWRITEBYTECODE environment variable:

```
export PYTHONDONTWRITEBYTECODE=1
```

You may want to add this to your shell's configuration file (e.g., .bashrc or .zshrc) to make it permanent.