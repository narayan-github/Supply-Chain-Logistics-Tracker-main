import os

def get_adls_connection_string():
    conn_str = os.getenv("ADLS_CONNECTION_STRING")

    if not conn_str:
        raise ValueError("❌ ADLS_CONNECTION_STRING is missing")

    return conn_str


def get_container_name():
    return os.getenv("ADLS_CONTAINER_NAME", "bronze")


def get_data_folder():
    return os.getenv("DATA_FOLDER", "./data")