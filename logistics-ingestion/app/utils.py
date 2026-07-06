from azure.storage.blob import BlobServiceClient
from datetime import datetime


def create_blob_service_client(connection_string):
    return BlobServiceClient.from_connection_string(connection_string)


def generate_blob_path(file_name, use_timestamp=False):
    if use_timestamp:
        timestamp = datetime.now().strftime("%Y-%m-%d")
        return f"raw/{timestamp}/{file_name}"
    else:
        return f"raw/{file_name}"


def upload_file(blob_service_client, container_name, file_path, blob_name):
    try:
        blob_client = blob_service_client.get_blob_client(
            container=container_name,
            blob=blob_name
        )

        with open(file_path, "rb") as data:
            blob_client.upload_blob(data, overwrite=True)

        print(f"✅ Uploaded: {blob_name}")

    except Exception as e:
        print(f"❌ Error uploading {blob_name}: {str(e)}")