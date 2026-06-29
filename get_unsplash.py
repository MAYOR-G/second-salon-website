import requests
import re
import sys

query = sys.argv[1]
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
url = f'https://unsplash.com/s/photos/{query}'
response = requests.get(url, headers=headers)
html = response.text
matches = re.findall(r'"id":"([a-zA-Z0-9_-]{10,12})"', html)
# Let's just find anything matching photo-XXXXX
matches2 = re.findall(r'photo-[a-zA-Z0-9_-]{11,}', html)
print(f"Results for {query}:")
print(set(matches2[:20]))
