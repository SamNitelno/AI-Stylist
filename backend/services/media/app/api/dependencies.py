from fastapi import HTTPException, UploadFile

MAX_SIZE_MB = 5
ALLOWED_CONTENT_TYPES = ("image/jpeg", "image/png", "image/webp")


def validate_image(file: UploadFile) -> UploadFile:
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail={
                "code": "INVALID_CONTENT_TYPE",
                "allowed": ALLOWED_CONTENT_TYPES,
            },
        )

    if file.size / (1024 * 1024) > MAX_SIZE_MB:
        raise HTTPException(
            status_code=413,
            detail={
                "code": "IMAGE_TOO_LARGE",
                "max_size": str(MAX_SIZE_MB),
            },
        )

    return file
