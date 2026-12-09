# Read the .env file and store its values in variables
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# JSON files where products and orders are stored
DATA_DIR = BASE_DIR / os.getenv("DATA_DIR", "data")
PRODUCTS_FILE = DATA_DIR / os.getenv("PRODUCTS_FILE", "products.json")
ORDERS_FILE = DATA_DIR / os.getenv("ORDERS_FILE", "orders.json")
