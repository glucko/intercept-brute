import requests
import re

WORD_LIST = "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
WORD_RE_TEMPLATE = r"^[A-Za-z]{%d,%d}$"

def download_and_filter_wordlist(
    download_url: str = WORD_LIST,
    out_path: str = "words_3_8.txt",
    min_len: int = 3,
    max_len: int = 8,
) -> int:
    """
    Download a remote words file (one-per-line), keep only alphabetic words of length
    between min_len and max_len (inclusive) and lowercase them
    """

    # adds length limit to pattern
    pattern = re.compile(WORD_RE_TEMPLATE % (min_len, max_len))
    r = requests.get(download_url, timeout=60)
    r.raise_for_status()
    raw = r.text.splitlines()

    found = set()
    for line in raw:
        word = line.strip()
        if not word:
            continue
        # keep words that fit pattern, eg letters nad within range
        if pattern.match(word):
            found.add(word.lower())

    sorted_list = sorted(found)
    with open(out_path, "w", encoding="utf8") as outf:
        for word in sorted_list:
            outf.write(word + "\n")

    return len(sorted_list)


if __name__ == "__main__":
    text_out = "words_3_8.txt"

    count = download_and_filter_wordlist(
        out_path=text_out,
        min_len=3,
        max_len=8,
    )

    print("Done.")
