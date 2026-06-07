#!./bin/bash

cd "$(dirname "$0")/../.."

echo "Current directory: $(pwd)"

mkdir -p backend/microservices/user/app/services
mkdir -p backend/microservices/media/app/services
mkdir -p backend/microservices/try_on/app/services
mkdir -p backend/microservices/wardrobe/app/services

openssl ecparam -name prime256v1 -genkey -noout -out backend/microservices/user/app/services/private.pem
openssl ec -in backend/microservices/user/app/services/private.pem -pubout -out backend/microservices/user/app/services/public.pem

cp backend/microservices/user/app/services/public.pem backend/microservices/media/app/services/public.pem
cp backend/microservices/user/app/services/public.pem backend/microservices/try_on/app/services/public.pem
cp backend/microservices/user/app/services/public.pem backend/microservices/wardrobe/app/services/public.pem

echo "Files in user/app/services:"
ls -la backend/microservices/user/app/services/