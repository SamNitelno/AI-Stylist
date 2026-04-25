import aioboto3
from app.core.settings import settings


class S3Service:
    def __init__(self):
        self.endpoint = settings.YANDEX_S3_ENDPOINT
        self.bucket = settings.YANDEX_S3_BUCKET

        self.base_url = f"{self.endpoint}/{self.bucket}"

        self.session = aioboto3.Session(
            aws_access_key_id=settings.YANDEX_S3_ACCESS_KEY,
            aws_secret_access_key=settings.YANDEX_S3_SECRET_KEY,
            region_name=settings.REGION_NAME,
        )

    async def upload_file(
        self,
        file_content: bytes,
        s3_key: str,
        content_type: str,
        is_public: bool = True,
    ) -> str:
        prefix = "public" if is_public else "private"
        final_key = f"{prefix}/{s3_key}"

        async with self.session.client(
            "s3", endpoint_url=self.endpoint
        ) as client:
            await client.put_object(
                Bucket=self.bucket,
                Key=final_key,
                Body=file_content,
                ContentType=content_type,
                ACL="public-read",
            )

        if is_public:
            return f"{self.bucket}/{final_key}"

        return f"{self.bucket}/{final_key}"


s3_service = S3Service()
