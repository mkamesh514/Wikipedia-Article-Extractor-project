import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, unquote


def validate_url(url):
    """Validate Wikipedia article URL."""
    try:
        parsed = urlparse(url)

        return (
            parsed.scheme in ["http", "https"]
            and parsed.netloc.lower() in [
                "en.wikipedia.org",
                "www.en.wikipedia.org"
            ]
            and parsed.path.startswith("/wiki/")
        )

    except Exception:
        return False


def extract_article(url):
    """Extract article title and main topics."""

    headers = {
        "User-Agent": "KnowledgeSeekersWikiExtractor/1.0 (Educational Project)"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Extract article title
        title_tag = soup.find("h1", id="firstHeading")

        if not title_tag:
            print("\nUnable to find article title.")
            return

        title = title_tag.get_text(strip=True)

        # Extract Contents section
        contents = soup.find(
            id="mw-panel-toc"
        ) or soup.find(
            id="toc"
        )

        topics = []

        if contents:
            for item in contents.select("li"):
                link = item.find("a")

                if link:
                    topic = link.get_text(" ", strip=True)

                    if topic and topic not in topics:
                        topics.append(topic)

        # Display results
        print("\n" + "=" * 50)
        print("       WIKIPEDIA ARTICLE DETAILS")
        print("=" * 50)

        print(f"\nArticle Title: {title}")

        print("\nMain Topics:")

        if topics:
            for index, topic in enumerate(topics, start=1):
                print(f"{index}. {topic}")
        else:
            print("No Contents section found in this article.")

        print("\n" + "=" * 50)

    except requests.exceptions.Timeout:
        print("\nError: Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("\nError: Check your internet connection.")

    except requests.exceptions.HTTPError as error:
        print(f"\nHTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"\nRequest Error: {error}")

    except Exception as error:
        print(f"\nUnexpected Error: {error}")


def main():

    print("=" * 50)
    print("     KNOWLEDGESEEKERS INC.")
    print("   WIKIPEDIA ARTICLE EXTRACTOR")
    print("=" * 50)

    while True:

        print("\n1. Extract Wikipedia Article")
        print("2. Exit")

        choice = input("\nEnter your choice (1/2): ").strip()

        if choice == "1":

            url = input(
                "\nEnter Wikipedia Article URL: "
            ).strip()

            if not validate_url(url):
                print(
                    "\nInvalid URL! Please enter a valid "
                    "English Wikipedia article URL."
                )
                continue

            print("\nExtracting article information...")

            extract_article(url)

        elif choice == "2":

            print("\nThank you for using Wikipedia Article Extractor!")
            print("Exiting application...")
            break

        else:

            print("\nInvalid choice! Please select 1 or 2.")


if __name__ == "__main__":
    main()
