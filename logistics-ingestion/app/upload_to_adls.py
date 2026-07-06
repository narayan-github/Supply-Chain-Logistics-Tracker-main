import os
from dotenv import load_dotenv

from config import (
    get_adls_connection_string,
    get_container_name,
    get_data_folder
)

from utils import (
    create_blob_service_client,
    generate_blob_path,
    upload_file
)

# Load env variables
load_dotenv()


def main():
    print("🚀 Starting ingestion process...")

    connection_string = get_adls_connection_string()
    container_name = get_container_name()
    data_folder = get_data_folder()

    blob_service_client = create_blob_service_client(connection_string)

    files = [
        "warehouses.csv",
        "routes.csv",
        "shipments.csv"
    ]

    for file_name in files:
        file_path = os.path.join(data_folder, file_name)

        if not os.path.exists(file_path):
            print(f"⚠️ File not found: {file_name}")
            continue

        blob_name = generate_blob_path(file_name, use_timestamp=False)

        upload_file(blob_service_client, container_name, file_path, blob_name)

    print("✅ Ingestion completed successfully.")


if __name__ == "__main__":
    main()