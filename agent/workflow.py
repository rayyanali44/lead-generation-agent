from agent.parser import parse_query
from browser.scraper import scrape_leads
from excel.exporter import export_to_excel
from datetime import datetime


def run_agent(user_prompt):

    business, location = parse_query(user_prompt)

    print(f"Business: '{business}'")
    print(f"Location: '{location}'")

    search_query = f"{business} {location}"

    print(f"Search Query: '{search_query}'")

    print(f"\nSearching for: {search_query}\n")

    leads = scrape_leads(search_query, location)

    filename = (
        f"output/leads_{business.replace(' ', '_')}_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    )

    export_to_excel(leads, filename)

    print("\n========== SUMMARY ==========")
    print(f"Search Query : {search_query}")
    print(f"Leads Found  : {len(leads)}")
    print(f"Saved To     : {filename}")

    return leads