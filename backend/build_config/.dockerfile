FROM python:3.13-slim AS base

WORKDIR /app
ENV PYTHONPATH=/app \
    PYTHONBUFFERED=1

RUN pip install --no-cache-dir --upgrade pip


FROM base AS catalog_service
COPY microservices/catalog/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/catalog/app ./app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS generation_service
COPY microservices/generation/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/generation/app ./app

CMD ["python", "-m", "app.main"]


FROM base AS media_service
COPY microservices/media/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/media/app ./app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS try_on_service
COPY microservices/try_on/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/try_on/app ./app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS user_service
COPY microservices/user/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/user/app ./app
COPY microservices/user/tests ./tests
RUN pip install --no-cache-dir pytest pytest-asyncio httpx faker

EXPOSE 8000
CMD python -m pytest tests/ -v --tb=short --junitxml=test-results.xml && \
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload


FROM base AS wardrobe_service
COPY microservices/wardrobe/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY microservices/wardrobe/app ./app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]