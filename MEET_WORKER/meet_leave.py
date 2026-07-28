from playwright.sync_api import Page
import time


def is_alone(page: Page) -> bool:
    """
    Returns True if the meeting shows 'Just you',
    meaning all other participants have left.
    """
    page.get_by_role("button", name="People").hover()
    try:
        page.get_by_role("button", name="joined Just you").wait_for(timeout=2000)
        return True
    except:
        return False


def leave_meeting(page: Page):
    page.get_by_role("button", name="Leave call").click()


def monitor_meeting(page: Page):
    while True:
        time.sleep(5)  

        if is_alone(page):
            print("Everyone has left. Leaving meeting...")
            leave_meeting(page)
            time.sleep(5)  # Wait for the leave action to complete
            print("Closing browser...")
            page.context.close()
            page.context.browser.close()
            print("Meeting left and browser closed.")

            break
