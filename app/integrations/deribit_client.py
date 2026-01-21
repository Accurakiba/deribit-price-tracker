import aiohttp

DERIBIT_URL = "https://www.deribit.com/api/v2/public/get_index_price"


class DeribitClient:
    async def get_index_price(self, ticker: str) -> float:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                DERIBIT_URL,
                params={"index_name": ticker},
                timeout=aiohttp.ClientTimeout(total=10),
            ) as response:
                response.raise_for_status()
                data = await response.json()
                return float(data["result"]["index_price"])
