import re

# REGEX pattern to match YouTube embed iframe and extract the video ID using a capturing group. The pattern looks for an iframe tag with a src attribute that contains the YouTube embed URL format, and captures the 11-character video ID.
MY_YOUTUBE_REGEX = re.compile(
        r'<iframe[^>]+src=["\']https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]{11})["\'][^>]*>',
        re.IGNORECASE,
    )


def main():
    print(parse(input("HTML: ")))

# Function to parse an HTML string and extract the YouTube video ID from an embed iframe.
def parse(s: str) -> str | None:
    if result := MY_YOUTUBE_REGEX.search(s):
        return f"https://youtu.be/{result.group(1)}"

    return None




if __name__ == "__main__":
    main()