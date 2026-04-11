import json
from dataclasses import dataclass

import requests
from loguru import logger


class ExtractionError(Exception):
    pass


@dataclass
class RangeData:
    total: int
    min_price: int
    max_price: int


class WBSearchRange:
    def __init__(self, search_phrase: str, cookies: dict | None = None):
        self.search_phrase = search_phrase
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:149.0) Gecko/20100101 Firefox/149.0",
            "Accept": "*/*",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
            "Referer": "https://www.wildberries.ru/catalog/0/search.aspx?page=1&sort=popular&search=%D0%BA%D1%80%D0%BE%D1%81%D1%81%D0%BE%D0%B2%D0%BA%D0%B8+%D0%BC%D1%83%D0%B6%D1%81%D0%BA%D0%B8%D0%B5&priceU=3600%3B149900&meta_charcs=false",
            "x-queryid": "qid156971201177547623120260407105718",
            "x-requested-with": "XMLHttpRequest",
            "x-spa-version": "14.4.2",
            "Connection": "keep-alive",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "Priority": "u=4",
        }
        self.params = {
            "ab_online_reranking": "seara",
            "appType": "1",
            "autoselectFilters": "false",
            "curr": "rub",
            "dest": "-1257786",
            "hide_vflags": "4294967296",
            "inheritFilters": "false",
            "lang": "ru",
            "query": self.search_phrase,
            "resultset": "filters",
            "scale": "5",
            "spp": "30",
            "suppressSpellcheck": "false",
        }
        self.cookies = cookies

        self.default_step = 500 * 100
        self.stop_parse_price = 100_000 * 100
        self.min_step = 30 * 100
        self.min_parse_count = 500
        self.max_parse_count = 5_000

    @staticmethod
    def _extract_range_data(data: json):
        try:
            total = data.get("data").get("total")
            filters = data.get("data").get("filters")
            min_price, max_price = None, None

            for filter in filters:
                if filter.get("name") == "Цена":
                    min_price = filter.get("minPriceU")
                    max_price = filter.get("maxPriceU")
                    break
            else:
                raise KeyError("Фильтр 'Цена' не найден")

            if not all([total, min_price, max_price]):
                return None

        except (KeyError, ValueError, AttributeError):
            logger.error("Не удалось получить диапазон значений парсинга")
            raise

        return RangeData(total, min_price, max_price)

    def _split_price_range(
        self, min_price: int, max_price: int, depth: int = 0
    ) -> list[RangeData]:
        if depth > 10:
            logger.warning("Превышен лимит рекурсии деления диапазона цен")
            return []

        if max_price - min_price <= self.min_step:
            logger.warning(
                "Достигнут минимальный шаг увеличения цены в диапазоне"
            )
            data = self._fetch_data(
                extra_params={"priceU": f"{min_price};{max_price}"}
            )
            range_data = self._extract_range_data(data=data)

            return [
                RangeData(range_data.total, min_price, max_price)
                if data
                else None
            ]

        data = self._fetch_data(
            extra_params={"priceU": f"{min_price};{max_price}"}
        )
        if data is None:
            logger.error("Не удалось получить данные")
            return []
        range_data = self._extract_range_data(data=data)

        if range_data.total <= self.max_parse_count:
            logger.info(
                f"Найден необходимый предел деления диапазона, total = {range_data.total}"
            )
            return [RangeData(range_data.total, min_price, max_price)]

        logger.warning(
            f"Начинаем деление диапазона из {range_data.total} товаров"
        )

        mid = (min_price + max_price) / 2

        left = self._split_price_range(
            min_price=min_price,
            max_price=mid,
            depth=depth + 1,
        )
        right = self._split_price_range(
            min_price=mid + 100,
            max_price=max_price,
            depth=depth + 1,
        )

        return left + right

    def _fetch_data(self, extra_params: dict | None = None):
        params = self.params.copy()

        if extra_params is not None:
            params.update(extra_params)

        response = requests.get(
            "https://www.wildberries.ru/__internal/u-search/exactmatch/ru/common/v18/search",
            params=params,
            cookies=self.cookies,
            headers=self.headers,
        )

        if response.status_code == 200:
            return response.json()

        logger.error(
            f"Ошибка при обращении к серверам WB: {response.status_code}"
        )

        if response.status_code == 429:
            ...

        return None

    def parse(self):
        logger.info(f"Начинаем парсинг по запросу: {self.search_phrase}")

        base_range = self._extract_range_data(data=self._fetch_data())
        logger.info(
            f"Всего по запросу найдено {base_range.total} товаров. "
            f"Минимальная цена {base_range.min_price / 100}. "
            f"Максимальная цена {base_range.max_price / 100}"
        )

        result: list[RangeData] = []
        current_min_price = base_range.min_price
        step = self.default_step

        while (current_min_price < base_range.max_price) and (
            current_min_price < self.stop_parse_price
        ):
            current_max_price = min(
                current_min_price + step,
                base_range.max_price,
                self.stop_parse_price,
            )

            logger.info(
                f"Текущий диапазон: {current_min_price / 100} - {current_max_price / 100}. Шаг {step / 100}."
            )

            range_data = self._extract_range_data(
                data=self._fetch_data(
                    extra_params={
                        "priceU": f"{current_min_price};{current_max_price}"
                    }
                )
            )

            if range_data is None:
                logger.info(
                    "Товаров в данном диапазоне не найдено. Поиск окончен"
                )
                break

            if range_data.total > self.max_parse_count:
                logger.warning(
                    f"Превышен лимит товаров на один запрос: {range_data.total} > {self.max_parse_count}"
                )

                sub_ranges = self._split_price_range(
                    current_min_price, current_max_price
                )
                result.extend(sub_ranges)

                current_min_price = current_max_price
                step = self.default_step
                continue
            elif range_data.total < self.min_parse_count:
                ratio = round(
                    max(self.min_parse_count / range_data.total / 4, 1.3), 2
                )
                logger.info(
                    f"Слишком мало товаров ({range_data.total}), увеличиваем шаг в {ratio} раз"
                )

                step = int(step * ratio)
                logger.info(f"Текущий шаг: {step / 100}")

                if current_min_price + step < min(
                    base_range.max_price, self.stop_parse_price
                ):
                    continue
            else:
                step = self.default_step

            result.append(
                RangeData(
                    range_data.total,
                    current_min_price,
                    current_max_price,
                )
            )

            current_min_price = current_max_price

        logger.info(f"Всего получилось {len(result)}")

        for range in result:
            logger.info(
                f"{range.min_price / 100} - {range.max_price / 100}: {range.total}"
            )

        return result


if __name__ == "__main__":
    cookies = {
        "x_wbaas_token": "1.1000.61c0d5de4b024c31a82e19dbf0e3c062.MTV8MTg1LjIyOS4xOTEuMzZ8TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NDsgcnY6MTQ5LjApIEdlY2tvLzIwMTAwMTAxIEZpcmVmb3gvMTQ5LjB8MTc3NjY4NTgyNnxyZXVzYWJsZXwyfGV5Sm9ZWE5vSWpvaUluMD18MHwzfDE3NzYwODEwMjZ8MQ==.MEYCIQDGgxHCexXkEposwCbapO4DEurLifz4ZNE4tQ0dXjQ6xAIhAO9c296gmruhPTQ34f0roOwnJRDvjApq8lG9Z5Z7gKMn",
        "_wbauid": "1569712011775476231",
        "_cp": "1",
    }
    WBSearchRange(search_phrase="кроссовки мужские", cookies=cookies).parse()
