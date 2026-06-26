"""MinIO/S3 storage client wrapper."""

from datetime import timedelta

from minio import Minio

from app.config import settings


class StorageClient:
    """Wrapper around MinIO client for presigned URLs and bucket operations."""

    def __init__(self):
        self.client = Minio(
            endpoint=settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE,
        )
        self.bucket_originals = settings.MINIO_BUCKET_ORIGINALS
        self.bucket_derivatives = settings.MINIO_BUCKET_DERIVATIVES

    def ensure_buckets(self):
        """Create storage buckets if they don't exist."""
        for bucket in [self.bucket_originals, self.bucket_derivatives]:
            if not self.client.bucket_exists(bucket):
                self.client.make_bucket(bucket)

    def generate_presigned_upload_url(
        self,
        object_key: str,
        content_type: str = "application/octet-stream",
        expires_in: int = 3600,
    ) -> str:
        """Generate a presigned PUT URL for direct browser upload."""
        return self.client.presigned_put_object(
            bucket_name=self.bucket_originals,
            object_name=object_key,
            expires=timedelta(seconds=expires_in),
        )

    def generate_presigned_download_url(
        self,
        bucket: str,
        object_key: str,
        expires_in: int = 3600,
    ) -> str:
        """Generate a presigned GET URL for secure download."""
        return self.client.presigned_get_object(
            bucket_name=bucket,
            object_name=object_key,
            expires=timedelta(seconds=expires_in),
        )

    def download_file(self, bucket: str, object_key: str, file_path: str):
        """Download an object to a local file path."""
        self.client.fget_object(bucket, object_key, file_path)

    def upload_file(self, bucket: str, object_key: str, file_path: str, content_type: str = "application/octet-stream"):
        """Upload a local file to a bucket."""
        self.client.fput_object(bucket, object_key, file_path, content_type=content_type)


storage_client = StorageClient()
