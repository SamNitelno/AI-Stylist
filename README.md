# AI-stylist

## 1) Clone Project

```bash
git clone https://codelab.tpu.ru/ais83/ai-stylist.git
cd ai-stylist
git checkout <your-branch>
```

Клонирование репозитория и переход на рабочую ветку.

## 2) Build Docker Images Locally (From Scratch)

### Backend (all services via compose)

```bash
docker compose -f docker-compose.yaml build
```

Собирает образы всех backend-сервисов (и frontend из compose-файла).

### Backend (single service image manually)

```bash
docker build -f backend/build_config/.dockerfile --target user_service -t ai-stylist/user-service:local backend
docker build -f backend/build_config/.dockerfile --target wardrobe_service -t ai-stylist/wardrobe-service:local backend
docker build -f backend/build_config/.dockerfile --target try_on_service -t ai-stylist/try-on-service:local backend
docker build -f backend/build_config/.dockerfile --target generation_service -t ai-stylist/generation-service:local backend
docker build -f backend/build_config/.dockerfile --target catalog_service -t ai-stylist/catalog-service:local backend
docker build -f backend/build_config/.dockerfile --target media_service -t ai-stylist/media-service:local backend
```

Точечная сборка нужного сервиса через multi-stage target.

### Frontend (manual)

```bash
docker build -f frontend/Dockerfile -t ai-stylist/frontend:local frontend
```

Собирает frontend-образ (Node build + Nginx runtime).

## 3) Run Linters Locally

### Backend (Ruff)

```bash
python -m pip install --upgrade pip
python -m pip install ruff==0.15.12
cd backend
ruff check . --no-fix --statistics --output-format full
ruff format --check --diff .
```

Проверка правил и форматирования Python-кода.

### Frontend (ESLint)

```bash
cd frontend
npm install
npm run lint
```

Проверка TypeScript/React-кода через ESLint.

Подробный вывод локально:

```bash
cd frontend
npx eslint . --debug
```

## 4) How CI/CD Works

- Stages: `build` -> `lints` -> `tests`-> `deploy`).
- `build_job`: `docker compose build`.
- `lints_job_backend`: ставит Python + Ruff, берет `RUFF_VERSION` из CI variable или из `backend/services/*/requirements.txt`, запускает:
  - `ruff check . --verbose --no-fix --statistics --output-format full`
  - `ruff format --check --diff .`
- `lints_job_frontend`: использует `node:25-alpine`, переходит в `frontend`, ставит зависимости (`npm ci`, если есть `package-lock.json`, иначе `npm install`) и запускает `npm run lint` (`eslint .`).
- `deploy`: `docker compose up -d`.
- Поведение job стандартное: любой non-zero exit code = job failed, иначе success.

## 5) Project Structure

```text
ai-stylist/
  backend/
    build_config/.dockerfile
    pyproject.toml              # Ruff config
    services/
      user/
      wardrobe/
      try_on/
      generation/
      catalog/
      media/
  frontend/
    Dockerfile
    eslint.config.js
    package.json
  docker-compose.deploy.yaml
  .gitlab-ci.yml
```

`backend/services/*/requirements.txt` — зависимости Python по каждому сервису.