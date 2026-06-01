# Зависимости

```cmd
pip install aiosmtplib \
asyncpg \
fastapi \
fastapi-users \
fastapi-users-db-sqlalchemy \
pydantic \
pydantic-settings \
pyjwt\[crypto\] \
dotenv \
ruff \
sqlalchemy \
uvicorn
```

# Переменные окружения

Все переменные являются обязательными

Секреты, если это написано генерируются командой (cmd):
```cmd
python -c "import secrets;print(secrets.token_urlsafe(32))"
```


## Ссылки  

**DATABASE_URL**

Ссылка на базу данных в формате:  
postgresqz+asyncpg:\//<username\>:\<password\>@\<database_container_name\>:\<port\>/\<database_name\>

**Пример:**  
postgresql+asyncpg:\//admin:password@user-db:5432/user

**FRONTEND_URL**

Базовый URL фронтенд приложения  
http://localhost:3000

## Почта

**EMAIL_HOSTNAME**  
URL почтового сервера

**Пример:**  
smtp.gmail.com

**EMAIL_USERNAME**  
Почтовый адрес, с которого отправляются письма

**Пример:**  
example@mail.ru

**EMAIL_PASSWORD**  
Пароль от почты

## Авторизация гугл

**GOOGLE_CLIENT_ID**  
ID гугл клиента, постоянный и не изменяется

**GOOGLE_CLIENT_SECRET**  
Секрет от гугл клиента, постоянный и не изменяется

**GOOGLE_AUTH_SECRET**  
Нужен для подписи состояния авторизации, генерируется командой выше

# Секреты и ключи приложения

**Секреты:**  
Генерируются командой выше

- **RESET_PASSWORD_SECRET**  
Секрет для сброса пароля

- **VERIFICATION_SECRET**  
Секрет для верификации

**Приватный и публичный ключи для JWT**:   
Файлы private.pem и public.pem в формате .pem помещаются в папку /services/user  
В остальных сервисах публичный ключ должен лежать в папке /services

**Генерируются командой (bash) - выполняется автоматически при каждом bilde Docker**  
Для приватного ключа:
```bash
openssl ecparam -name prime256v1 -genkey -noout -out /app/microservices/user/app/services/private.pem
```
Публичный ключ из приватного: 
```bash 
openssl ec -in /app/microservices/user/app/services/private.pem -pubout -out /app/microservices/user/app/services/public.pem
```


