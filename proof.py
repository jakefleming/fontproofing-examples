import json
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def get(url):
    with urlopen(Request(url, headers={"User-Agent": "FontproofingExample/1.0 (+https://fontproofing.com/api)"}), timeout=20) as response:
        return json.load(response)

language = sys.argv[1] if len(sys.argv) > 1 else "Vietnamese"
query = urlencode(dict(language=language, collection="Encyclopedia", limit=1))
matches = get("https://fontproofing.com/api/v1/proofs?" + query)["proofs"]
if not matches:
    sys.exit("No longer passage found for " + language)
proof = get(matches[0]["apiUrl"])
for key in ("title", "text", "credit", "sourceUrl", "rights", "proofUrl", "hellboxUrl"):
    print(proof[key], end="\n\n")
