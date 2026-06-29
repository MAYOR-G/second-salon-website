import urllib.request
import re
import sys
import json

query = sys.argv[1]
url = f"https://www.pexels.com/search/{query}/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    matches = re.findall(r'https://images.pexels.com/photos/(\d+)/pexels-photo-\1\.jpeg', html)
    unique_ids = list(set(matches))[:3]
    for id in unique_ids:
        print(f"https://images.pexels.com/photos/{id}/pexels-photo-{id}.jpeg?auto=compress&cs=tinysrgb&w=1000")
except Exception as e:
    print(e)
