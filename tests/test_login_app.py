"""Selenium test suite (headless Chrome) for the DevOps Lab Terminal PHP + MySQL app."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import VALID_EMAIL, VALID_PASSWORD

WAIT = 20
EMAIL = (By.NAME, "email")
PASSWORD = (By.NAME, "password")
SUBMIT = (By.ID, "m_login_signin_submit")
ERROR_ALERT = (By.CSS_SELECTOR, ".m-login__form .alert-danger span")
FIELD_ERROR = (By.CSS_SELECTOR, ".form-control-feedback")"""Selenium test suite (headless Chrome) for the DevOps Lab Terminal PHP + MySQL app."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import VALID_EMAIL, VALID_PASSWORD

WAIT = 20
EMAIL = (By.NAME, "email")
PASSWORD = (By.NAME, "password")
SUBMIT = (By.ID, "m_login_signin_submit")
ERROR_ALERT = (By.CSS_SELECTOR, ".m-login__form .alert-danger span")
FIELD_ERROR = (By.CSS_SELECTOR, ".form-control-feedback")
def open_login(driver, base_url):
    driver.get(base_url + "/index.php")
    WebDriverWait(driver, WAIT).until(EC.presence_of_element_located(SUBMIT))
    WebDriverWait(driver, WAIT).until(
        lambda d: d.execute_script("return document.readyState") != "loading"
    )


def login(driver, base_url, email, password):
    open_login(driver, base_url)
    driver.find_element(*EMAIL).clear()
    driver.find_element(*EMAIL).send_keys(email)
    driver.find_element(*PASSWORD).clear()
    driver.find_element(*PASSWORD).send_keys(password)
    driver.find_element(*SUBMIT).click()

def wait_for_error(driver):
    return WebDriverWait(driver, WAIT).until(EC.visibility_of_element_located(ERROR_ALERT))

# ---------------- Login page UI ----------------

def test_01_login_page_loads(driver, base_url):
    open_login(driver, base_url)
    assert "index.php" in driver.current_url
    assert driver.find_element(By.ID, "m_login").is_displayed()


def test_02_login_page_title(driver, base_url):
    open_login(driver, base_url)
    assert driver.title == "DevOps Lab Terminal | Web Application"


def test_03_registration_number_displayed(driver, base_url):
    open_login(driver, base_url)
    assert "FA23-BDS-062" in driver.find_element(By.TAG_NAME, "h3").text


def test_04_logo_is_loaded(driver, base_url):
    open_login(driver, base_url)
    logo = driver.find_element(By.CSS_SELECTOR, ".m-login__logo img")
    WebDriverWait(driver, WAIT).until(
        lambda d: d.execute_script("return arguments[0].complete && arguments[0].naturalWidth > 0", logo)
    )
    assert logo.get_attribute("src").endswith("assets/img/logo.png")


def test_05_sign_in_heading(driver, base_url):
    open_login(driver, base_url)
    assert driver.find_element(By.CLASS_NAME, "m-login__title").text.strip() == "Sign In"


def test_06_email_field_present(driver, base_url):
    open_login(driver, base_url)
    field = driver.find_element(*EMAIL)
    assert field.is_enabled()
    assert field.get_attribute("placeholder") == "Email"


def test_07_password_field_is_masked(driver, base_url):
    open_login(driver, base_url)
    field = driver.find_element(*PASSWORD)
    assert field.get_attribute("type") == "password"
    assert field.get_attribute("placeholder") == "Password"
def test_08_sign_in_button(driver, base_url):
    open_login(driver, base_url)
    btn = driver.find_element(*SUBMIT)
    assert btn.is_displayed() and btn.is_enabled()
    assert btn.text.strip() == "Sign In"


def test_09_form_posts_to_index(driver, base_url):
    open_login(driver, base_url)
    form = driver.find_element(By.CSS_SELECTOR, "form.m-login__form")
    assert form.get_attribute("method").lower() == "post"
    assert form.get_attribute("action").endswith("index.php")


def test_10_welcome_panel_text(driver, base_url):
    open_login(driver, base_url)
    assert driver.find_element(By.CLASS_NAME, "m-login__welcome").text.strip() == "DevOps Terminal Exam"
    assert "Comsats University, Islamabad" in driver.find_element(By.CLASS_NAME, "m-login__msg").text


# ---------------- Client-side validation ----------------

def test_11_empty_submit_shows_required_errors(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*SUBMIT).click()
    errors = WebDriverWait(driver, WAIT).until(EC.visibility_of_all_elements_located(FIELD_ERROR))
    assert len(errors) == 2
    assert "index.php" in driver.current_url


def test_12_invalid_email_format_rejected(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*EMAIL).send_keys("not-an-email")
    driver.find_element(*PASSWORD).send_keys("whatever")
    driver.find_element(*SUBMIT).click()
    err = WebDriverWait(driver, WAIT).until(EC.visibility_of_element_located(FIELD_ERROR))
    assert "email" in err.text.lower()
    assert "home.php" not in driver.current_url





def test_11_empty_submit_shows_required_errors(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*SUBMIT).click()
    errors = WebDriverWait(driver, WAIT).until(EC.visibility_of_all_elements_located(FIELD_ERROR))
    assert len(errors) == 2
    assert "index.php" in driver.current_url


def test_12_invalid_email_format_rejected(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*EMAIL).send_keys("not-an-email")
    driver.find_element(*PASSWORD).send_keys("whatever")
    driver.find_element(*SUBMIT).click()
    err = WebDriverWait(driver, WAIT).until(EC.visibility_of_element_located(FIELD_ERROR))
    assert "email" in err.text.lower()
    assert "home.php" not in driver.current_url
# ---------------- Client-side validation ----------------

def test_11_empty_submit_shows_required_errors(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*SUBMIT).click()
    errors = WebDriverWait(driver, WAIT).until(EC.visibility_of_all_elements_located(FIELD_ERROR))
    assert len(errors) == 2
    assert "index.php" in driver.current_url


def test_12_invalid_email_format_rejected(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*EMAIL).send_keys("not-an-email")
    driver.find_element(*PASSWORD).send_keys("whatever")
    driver.find_element(*SUBMIT).click()
    err = WebDriverWait(driver, WAIT).until(EC.visibility_of_element_located(FIELD_ERROR))
    assert "email" in err.text.lower()
    assert "home.php" not in driver.current_url


# ---------------- Database-backed authentication ----------------

def test_13_valid_login_redirects_home(driver, base_url):
    login(driver, base_url, VALID_EMAIL, VALID_PASSWORD)
    WebDriverWait(driver, WAIT).until(EC.url_contains("home.php"))
    assert "home.php" in driver.current_url


def test_14_home_shows_success_message(driver, base_url):
    login(driver, base_url, VALID_EMAIL, VALID_PASSWORD)
    heading = WebDriverWait(driver, WAIT).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "m-portlet__head-text"))
    )
    assert heading.text.strip() == "Logged in Successfully"
    assert driver.title == "DevOps Terminal Exam | Home"


def test_15_login_with_enter_key(driver, base_url):
    open_login(driver, base_url)
    driver.find_element(*EMAIL).send_keys(VALID_EMAIL)
    driver.find_element(*PASSWORD).send_keys(VALID_PASSWORD, Keys.ENTER)
    WebDriverWait(driver, WAIT).until(EC.url_contains("home.php"))


def test_16_wrong_password_shows_error(driver, base_url):
    login(driver, base_url, VALID_EMAIL, "wrongpassword")
    assert "Incorrect email or password" in wait_for_error(driver).text
    assert "home.php" not in driver.current_url


def test_17_unregistered_email_shows_error(driver, base_url):
    login(driver, base_url, "nobody@example.com", VALID_PASSWORD)
    assert "Incorrect email or password" in wait_for_error(driver).text
def test_18_password_is_case_sensitive(driver, base_url):
    login(driver, base_url, VALID_EMAIL, VALID_PASSWORD.upper())
    assert "Incorrect email or password" in wait_for_error(driver).text


def test_19_sql_injection_blocked(driver, base_url):
    login(driver, base_url, VALID_EMAIL, "' OR '1'='1")
    assert "Incorrect email or password" in wait_for_error(driver).text
    assert "home.php" not in driver.current_url


def test_20_email_kept_after_failed_login(driver, base_url):
    login(driver, base_url, "someone@example.com", "badpass")
    wait_for_error(driver)
    assert driver.find_element(*EMAIL).get_attribute("value") == "someone@example.com"
    assert driver.find_element(*PASSWORD).get_attribute("value") == ""
