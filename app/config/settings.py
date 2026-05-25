import dotenv

dotenv.load_dotenv()

API_KEY = dotenv.get_key(".env", "ALPHA_VANTAGE_API_KEY")
API_URL = dotenv.get_key(".env", "TWELVE_DATA_API_URL")
DB_USER = dotenv.get_key(".env", "DB_USER")
DB_PASSWORD = dotenv.get_key(".env", "DB_PASSWORD")
DB_HOST = dotenv.get_key(".env", "DB_HOST")
DB_PORT = dotenv.get_key(".env", "DB_PORT")
DB_NAME = dotenv.get_key(".env", "DB_NAME")

