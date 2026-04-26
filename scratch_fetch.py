import urllib.request
import re

try:
    req = urllib.request.Request(
        'https://nucleii.in/', 
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8')
    matches = set(re.findall(r'https://nucleii\.in/wp-content/uploads/[^\"\' ]+\.(?:png|jpg|jpeg|webp)', html))
    for m in sorted(matches):
        print(m)
except Exception as e:
    print("Error:", e)
