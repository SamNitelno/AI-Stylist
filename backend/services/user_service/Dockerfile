FROM python:3.13

WORKDIR /user_service
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY .env ./
WORKDIR /user_service/src
COPY src ./

EXPOSE 8000
CMD ["uvicorn", "app.app:app", "--host", "localhost", "--port", "8000", "--reload"]