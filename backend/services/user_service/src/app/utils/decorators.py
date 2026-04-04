import asyncio
from functools import wraps


class Retry:
    def __init__(
        self,
        repeat,
        wait_time,
        exceptions: type[Exception]
        | tuple[type[Exception], ...]
        | None = None,
    ):
        self.repeat = repeat
        self.wait_time = wait_time
        self.exceptions = exceptions or Exception

    def __call__(self, func: callable) -> callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(self.repeat):
                try:
                    result = await func(*args, **kwargs)
                    return result
                except self.exceptions as e:
                    last_exception = e
                    print(
                        f"Ошибка при {attempt} попытке выполнить функцию {func.__name__}: {e}"
                    )
                    print(f"Повторная попытка через {self.wait_time} секунд")
                    await asyncio.sleep(self.wait_time)

            print(
                f"Функция {func.__name__} провалилась после {self.repeat} попыток"
            )
            raise last_exception

        return wrapper
