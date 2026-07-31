import re
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import TimeoutError

from browser.browser import launch_browser
from models.lead import Lead
from config import MAX_LEADS


EMAIL_REGEX = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"


def scrape_company_website(browser, url):

    pages_to_try = [
        "",
        "/contact",
        "/contact-us",
        "/contactus",
        "/about",
    ]

    visited = set()

    page = browser.new_page()

    try:

        for path in pages_to_try:

            full_url = url.rstrip("/") + path

            if full_url in visited:
                continue

            visited.add(full_url)

            try:

                page.goto(
                    full_url,
                    wait_until="domcontentloaded",
                    timeout=10000
                )

                page.wait_for_timeout(1500)

                # -------- mailto links --------

                links = page.locator("a[href^='mailto:']")

                for i in range(links.count()):

                    href = links.nth(i).get_attribute("href")

                    if href:

                        email = (
                            href.replace("mailto:", "")
                            .split("?")[0]
                            .strip()
                        )

                        if email:
                            return email

                # -------- page text --------

                text = page.locator("body").inner_text()

                emails = re.findall(EMAIL_REGEX, text)

                if emails:
                    return emails[0]

            except Exception:
                continue

    finally:

        page.close()

    return ""

def extract_business_details(page):

    name = ""
    phone = ""
    website = ""
    address = ""

    # ---------- NAME ----------
    try:
        name = page.locator("h1").inner_text().strip()
    except:
        pass

    # ---------- PHONE ----------
    try:
        aria = page.locator('button[aria-label^="Phone:"]').first.get_attribute("aria-label")

        if aria:
            phone = aria.replace("Phone:", "").strip()

    except:
        pass

    # ---------- ADDRESS ----------
    try:
        aria = page.locator('button[aria-label^="Address:"]').first.get_attribute("aria-label")

        if aria:
            address = aria.replace("Address:", "").strip()

    except:
        pass

    # ---------- WEBSITE ----------
    try:
        website = page.locator('a[aria-label^="Website:"]').first.get_attribute("href")

    except:
        pass

    return {
        "name": name,
        "phone": phone,
        "website": website,
        "address": address
    }

def scrape_leads(query, location):

    playwright, browser, page = launch_browser()

    leads = []

    try:

        page.goto("https://www.google.com/maps", wait_until="domcontentloaded")

        search_box = page.get_by_role("combobox")
        search_box.fill(f"{query} {location}")
        search_box.press("Enter")

        # Wait for search results
        page.wait_for_timeout(5000)

        # Scroll the results panel so more businesses load
        results_panel = page.locator('div[role="feed"]').first

        for _ in range(10):
            results_panel.evaluate("(el) => el.scrollBy(0, 3000)")
            page.wait_for_timeout(1500)

        # Get all business links
        links = page.locator('a[href*="/maps/place/"]')

        total_links = links.count()

        business_links = []

        seen = set()

        for i in range(total_links):

            try:

                href = links.nth(i).get_attribute("href")
                name = links.nth(i).inner_text().strip()

                if not href or not name:
                    continue

                if name in seen:
                    continue

                seen.add(name)

                business_links.append(
                    {
                        "name": name,
                        "maps_link": href
                    }
                )

            except Exception:
                continue

        # Visit each business
        for business in business_links:

            try:

                page.goto(business["maps_link"])
                page.wait_for_timeout(2500)

                details = extract_business_details(page)

                website = details["website"]
                email = ""

                if website:
                    email = scrape_company_website(
                        browser,
                        website
                    )

                lead = Lead(
                    name=details["name"] or business["name"],
                    email=email,
                    phone=details["phone"],
                    website=website,
                    location=details["address"] or location
                )

                leads.append(lead)

                print(f"Collected {len(leads)}: {lead.name}")

                if len(leads) >= MAX_LEADS:
                    break

            except Exception:
                continue

    except TimeoutError:

        print("Google Maps took too long to load.")

    finally:

        browser.close()
        playwright.stop()

    return leads