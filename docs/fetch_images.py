# -*- coding: utf-8 -*-
"""下载商品实拍图到 frontend/public/images，命名与商品 id 对应。"""
import os
import urllib.request

BASE = 'D:/JAVA/yuzhou-shop/frontend/public/images'
os.makedirs(BASE, exist_ok=True)

IMAGES = {
    1: 'https://aka.doubaocdn.com/l/g9jDzBUCbp',
    2: 'https://aka.doubaocdn.com/l/D0umd7Drsr',
    3: 'https://aka.doubaocdn.com/l/jOxiU500Rv',
    4: 'https://aka.doubaocdn.com/l/nOxCxaitKd',
    5: 'https://aka.doubaocdn.com/l/VWXUdHuurj',
    6: 'https://aka.doubaocdn.com/l/rrsw2wAruR',
    7: 'https://aka.doubaocdn.com/l/vQAgwzyNFL',
    8: 'https://aka.doubaocdn.com/l/WIzIjwG6XK',
    9: 'https://aka.doubaocdn.com/l/UiBydOrkdQ',
    10: 'https://aka.doubaocdn.com/l/QU0jtBmHUE',
    11: 'https://aka.doubaocdn.com/l/fTEBg5EDeV',
    12: 'https://aka.doubaocdn.com/l/OD5UYFWjAN',
    13: 'https://aka.doubaocdn.com/l/4SFxWhga3x',
    14: 'https://aka.doubaocdn.com/l/nUWMVM0a3r',
    15: 'https://aka.doubaocdn.com/l/Gk8ZfFBu6k',
}


def main():
    ok = 0
    for pid, url in IMAGES.items():
        path = os.path.join(BASE, '%d.jpg' % pid)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            if len(data) < 8000:
                print('too-small', pid, len(data))
                continue
            with open(path, 'wb') as f:
                f.write(data)
            print('ok', pid, len(data))
            ok += 1
        except Exception as exc:
            print('fail', pid, exc)
    print('downloaded', ok)


if __name__ == '__main__':
    main()
