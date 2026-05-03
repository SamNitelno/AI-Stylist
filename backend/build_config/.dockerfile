FROM python:3.13-slim as base

WORKDIR /app
ENV PYTHOPATH /app \
    PYTHONBUFFERED=1

RUN pip install --no-cache-dir --upgrade pip


FROM base AS catalog_service
COPY ../services/catalog/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/catalog/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS generation_service
COPY ../services/generation/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/generation/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS media_service
COPY ../services/media/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/media/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS try_on_service
COPY ../services/try_on/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/try_on/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS user_service
COPY ../services/user/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/user/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM base AS wardrobe_service
COPY ../services/wardrobe/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && \
    rm ./requirements.txt

COPY ../services/wardrobe/app ./app   

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]