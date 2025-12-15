from scraper import scrape
from storage import save_snapshot, load_snapshot
from comparer import analyze_changes

URL = "https://books.toscrape.com/"
SNAPSHOT_NAME = "books_homepage"


def main():
    print("[INFO] Scraping page...")
    current_text = scrape(URL)

    old_text = load_snapshot(SNAPSHOT_NAME)

    if old_text is None:
        print("[INFO] First run detected. Saving snapshot.")
        save_snapshot(SNAPSHOT_NAME, current_text)
        return

    result = analyze_changes(old_text, current_text)

    if result["changed"]:
        print("[CHANGE DETECTED]")
        print(f"Difference size: {result['difference_size']} characters")
        save_snapshot(SNAPSHOT_NAME, current_text)
    else:
        print("[NO CHANGE]")


if __name__ == "__main__":
    main()
