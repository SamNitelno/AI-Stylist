import asyncio
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Generator

import requests
from app.core.db import get_async_session
from fastapi import Depends
from loguru import logger
from sqlalchemy.ext.asyncio import AsyncSession


# TODO sizes, is_available
@dataclass
class WBProduct:
    article: int
    root_id: int
    name: str
    colors: json
    brand: str
    category: str
    price: int
    image_urls: list[str]
    is_available: bool


class ExtractionError(Exception):
    pass


class WBParseCatalog:
    def __init__(self, search_phrase, price_descending=True):
        self.price_descending = price_descending
        self.api_url = "https://www.wildberries.ru/__internal/u-search/exactmatch/ru/common/v18/search"
        self.cookies = {
            "x_wbaas_token": "1.1000.55c2cd4ba6da4a028745525cb7db9f5b.MHw2Mi42OC4xMzAuNHxNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0OyBydjoxNDkuMCkgR2Vja28vMjAxMDAxMDEgRmlyZWZveC8xNDkuMHwxNzc2OTU0NTgyfHJldXNhYmxlfDJ8ZXlKb1lYTm9Jam9pSW4wPXwwfDN8MTc3NjM0OTc4Mnwx.MEQCIF0pDAUtXZHelVuGoK/nZJhQWrihpgWaSGWMrcve0hzGAiA9U86C/7PXFhO9kF4faF+A33lYBQVbEK4E0VAQvNnsjw==",
            "_wbauid": "8600245571775744990",
        }
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:149.0) Gecko/20100101 Firefox/149.0",
            "Accept": "*/*",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
            "Referer": "https://www.wildberries.ru/catalog/0/search.aspx?page=1&sort=pricedown&search=%D0%BA%D1%80%D0%BE%D1%81%D1%81%D0%BE%D0%B2%D0%BA%D0%B8+%D0%BC%D1%83%D0%B6%D1%81%D0%BA%D0%B8%D0%B5&meta_charcs=false",
            "x-queryid": "qid860024557177574499020260409142953",
            "x-requested-with": "XMLHttpRequest",
            "x-spa-version": "14.4.4",
            "Connection": "keep-alive",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "Priority": "u=4",
        }
        self.params = {
            "ab_daily_autotest": "test_group3",
            "ab_online_reranking": "seara",
            "appType": "1",
            "curr": "rub",
            "dest": "-2688921",
            "hide_vflags": "4294967296",
            "lang": "ru",
            "query": search_phrase,
            "sort": "pricedown" if price_descending else "priceup",
            "spp": "30",
            "suppressSpellcheck": "false",
        }
        self.search_phrase = search_phrase

    def _get_max_price(self) -> tuple[float, float] | None:
        params = self.params.copy()

        params.update({"resultset": "filters"})

        response = requests.get(
            self.api_url,
            params=params,
            cookies=self.cookies,
            headers=self.headers,
        )

        if response.status_code == 200:
            try:
                data = response.json()
                filters = data.get("data").get("filters")
                min_price, max_price = None, None

                for filter in filters:
                    if filter.get("name") == "Цена":
                        min_price = filter.get("minPriceU")
                        max_price = filter.get("maxPriceU")
                        break
                else:
                    raise KeyError("Фильтр 'Цена' не найден")

            except (KeyError, ValueError, AttributeError):
                logger.error("Не удалось получить диапазон значений парсинга")
                raise

            return min_price / 100, max_price / 100

        return None

    def _fetch(self, page:int=1, min_price:int=0, max_price:int=1_000_000) -> dict | None:
        params = self.params.copy()

        params.update(
            {
                "page": page,
                "priceU": f"{min_price * 100};{max_price * 100}",
                "resultset": "catalog",
            }
        )

        response = requests.get(
            self.api_url,
            params=params,
            cookies=self.cookies,
            headers=self.headers,
        )

        data = response.json()

        if response.status_code == 200:
            return data
        elif response.status_code == 500:
            return None

        return None

    def _extract(self, data: json) -> list[WBProduct]:
        products = data.get("products", [])

        result: list[WBProduct] = []

        try:
            for product in products:
                article = product.get("id")
                root_id = product.get("root")
                name = product.get("name")

                colors = []
                for color in product.get("colors", []):
                    colors.append(color.get("name"))

                brand = product.get("brand")
                category = product.get("entity")

                price = (
                    product.get("sizes")[0].get("price").get("product") / 100
                )

                is_available = product.get("totalQuantity", 0) > 0

                image_count = product.get("pics")
                image_urls = []
                host = self._get_host(article)
                base_url = f"https://basket-{host}.wbbasket.ru/vol{article // 100000}/part{article // 1000}/{article}/images/big/"

                for i in range(1, image_count + 1):
                    image_urls.append(base_url + f"{i}.webp")

                wb_product = WBProduct(
                    article=article,
                    root_id=root_id,
                    name=name,
                    colors=colors,
                    brand=brand,
                    category=category,
                    price=price,
                    is_available=is_available,
                    image_urls=image_urls,
                )

                result.append(wb_product)

        except KeyError:
            logger.error(f"Не удалось спарсить продукт: {product.article}")
            raise

        return result

    def save_to_file(
        self,
        data: list[WBProduct],
        range: int | None = None,
        page: int | None = None,
    ) -> None:
        examples_folder = Path(__file__).parent.parent / "examples"
        
        with open(examples_folder / "test.txt", "a", encoding="utf-8") as file:
            for product in data:
                file.write(f"===[{range}]=====[{page}]===\n")

                for attr, value in product.__dict__.items():
                    file.write(f"{attr}: {value}\n")

    def save(
        self,
        data: list[WBProduct],
        db: Annotated[AsyncSession, Depends(get_async_session)],
        range: int | None = None,
        page: int | None = None,
    ) -> None:
        print(db.info)
        


    def parse(self, ranges, page_start=1, page_end=61) -> Generator[list[WBProduct], None, None]:
        """Осуществляет парсинг по запросу

        Аргументы:
            ranges - ranges заданный как 1 парсит 6000 товаров при page_start = 1 и page_end = 61
            page_start - страница с которой начинаем парсинг
            page_end - страница на которой парсинг заканчивается

        Возращает:
            s
        """

        logger.info(f"Начинаем парсинг по запросу: {self.search_phrase}")

        min_price, max_price = self._get_max_price()
        products: list[WBProduct]  = []

        for idx in range(1, ranges + 1):
            logger.info(f"Начинаю парсинг {idx} диапазона...")

            for page in range(page_start, page_end+1):
                data = self._fetch(page, min_price, max_price)
                products = self._extract(data)

                logger.info(
                    f"Спарсил {len(products)} товаров со страницы {page}"
                )

                if not products:
                    break

                logger.info("Сохраняю спаршенные товары...")
                yield products

                if page == 60:
                    logger.info(
                        "Дошел до последней страницы, обновляю ценовой диапазон"
                    )

                    if self.price_descending:
                        max_price = products[-1].price - 1
                        logger.info(f"Новая максимальная цена: {max_price}")
                    else:
                        min_price = products[-1].price + 1
                        logger.info(f"Новая минимальная цена: {min_price}")

            if not products:
                logger.info("Парсинг завершен: новых товаров не найдено.")
                return

        logger.info("Парсинг завершен!")

    def _get_host(self, article: int):
        """По значению part определяем номер хоста
        (это код сайта WB адаптированный под Python)"""

        # Вычисляем часть (vol) - целочисленное деление article на 100 000
        part = article // 100000

        if 0 <= part <= 143:
            return "01"
        elif part <= 287:
            return "02"
        elif part <= 431:
            return "03"
        elif part <= 719:
            return "04"
        elif part <= 1007:
            return "05"
        elif part <= 1061:
            return "06"
        elif part <= 1115:
            return "07"
        elif part <= 1169:
            return "08"
        elif part <= 1313:
            return "09"
        elif part <= 1601:
            return "10"
        elif part <= 1655:
            return "11"
        elif part <= 1919:
            return "12"
        elif part <= 2045:
            return "13"
        elif part <= 2189:
            return "14"
        elif part <= 2405:
            return "15"
        elif part <= 2621:
            return "16"
        elif part <= 2837:
            return "17"
        elif part <= 3053:
            return "18"
        elif part <= 3269:
            return "19"
        elif part <= 3485:
            return "20"
        elif part <= 3701:
            return "21"
        elif part <= 3917:
            return "22"
        elif part <= 4133:
            return "23"
        elif part <= 4349:
            return "24"
        elif part <= 4565:
            return "25"
        elif part <= 4877:
            return "26"
        elif part <= 5189:
            return "27"
        elif part <= 5501:
            return "28"
        elif part <= 5813:
            return "29"
        elif part <= 6125:
            return "30"
        elif part <= 6437:
            return "31"
        elif part <= 6749:
            return "32"
        elif part <= 7061:
            return "33"
        elif part <= 7373:
            return "34"
        elif part <= 7685:
            return "35"
        elif part <= 7997:
            return "36"
        elif part <= 8309:
            return "37"
        elif part <= 8741:
            return "38"
        elif part <= 9173:
            return "39"
        elif part <= 9605:
            return "40"
        else:
            return "41"


# if __name__ == "__main__":
#     parser = WBParseCatalog("кроссовки мужские")

#     asyncio.run(create_db_and_tables())

#     parser.save([])

#     #parser.parse(ranges=1, page_start=1, page_end=2)
