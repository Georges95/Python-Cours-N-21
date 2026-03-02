import asyncio
import time

import httpx


URLS = {
    "products": "https://fakestoreapi.com/products",
    "users": "https://jsonplaceholder.typicode.com/users",
    "posts": "https://jsonplaceholder.typicode.com/posts",
}


async def fetch(
        client: httpx.AsyncClient, name: str, url: str) -> tuple[str, int]:
    response = await client.get(url)
    response.raise_for_status()
    data = response.json()
    return name, len(data)


async def fetch_all_async() -> dict:
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = []

        for name, url in URLS.items():
            tasks.append(fetch(client, name, url))

        results = await asyncio.gather(*tasks)

    return {name: count for name, count in results}


def fetch_all_sync() -> dict:
    import requests

    results = {}
    for name, url in URLS.items():
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        results[name] = len(r.json())

    return results


def main() -> None:
    print("=== Comparaison Sync vs Async ===")

    # Sync
    start = time.perf_counter()
    sync_result = fetch_all_sync()
    sync_time = time.perf_counter() - start

    # Async
    start = time.perf_counter()
    async_result = asyncio.run(fetch_all_async())
    async_time = time.perf_counter() - start

    print("\nRésultats :")
    print("Sync :", sync_result)
    print("Async:", async_result)

    print("\nTemps d'exécution :")
    print(f"Sync  : {sync_time:.2f} s")
    print(f"Async : {async_time:.2f} s")


if __name__ == "__main__":
    main()