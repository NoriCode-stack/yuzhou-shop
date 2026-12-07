# -*- coding: utf-8 -*-
"""轻量并发测试：统计 /api/products 在固定并发下的响应时间与错误率。"""
import json
import statistics
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = 'http://localhost:9090/api/products?page=1&pageSize=10'
TOTAL = 200
CONCURRENCY = 10


def once(_):
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(URL, timeout=10) as resp:
            body = resp.read()
            ok = resp.status == 200 and b'"code":200' in body
    except Exception:
        ok = False
    return ok, (time.perf_counter() - start) * 1000


def main():
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        results = list(pool.map(once, range(TOTAL)))
    lat = sorted(r[1] for r in results)
    errs = sum(1 for r in results if not r[0])
    p90 = lat[int(len(lat) * 0.9) - 1]
    summary = {
        'total': TOTAL,
        'concurrency': CONCURRENCY,
        'errors': errs,
        'error_rate': round(errs / TOTAL * 100, 2),
        'avg_ms': round(statistics.mean(lat), 2),
        'p90_ms': round(p90, 2),
        'max_ms': round(lat[-1], 2),
    }
    print(json.dumps(summary, ensure_ascii=False))
    with open('D:/JAVA/yuzhou-shop/docs/bench_result.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
