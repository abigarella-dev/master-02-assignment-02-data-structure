# Data Structure - Orders API

REST API developed with **FastAPI** to manage the products and orders of an online store. Products are stored in a **Binary Search Tree (BST)** and orders in a **singly linked list**, both implemented from scratch. Data is serialized to and deserialized from **JSON** files.

## Features

- Create products and retrieve them by ID
- Create orders made of multiple products, each with its own quantity
- Retrieve, list, update and delete orders
- Automatic stock management: stock is discounted when an order is created and returned when it is cancelled or deleted
- Order status flow (`pending`, `shipped`, `delivered`, `cancelled`) with controlled transitions
- Data persistence in JSON files, loaded again when the server starts
- Validate incoming data and handle errors using HTTP status codes

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON
- Binary Search Tree and linked list

## Project Structure

```text
master-02-assignment-02-data-structure/
├── configuration/
├── data/
├── data_structures/
├── models/
├── routers/
├── services/
├── tests/
├── main.py
├── .env
├── .env.template
├── .gitignore
├── requirements.txt
├── Orders_API_Documentation.md
└── README.md
```

| Folder | Content |
|---|---|
| `configuration/` | Paths of the JSON files, read from the `.env` file |
| `data/` | JSON files where products and orders are saved |
| `data_structures/` | `BinarySearchTree` (products) and `LinkedList` (orders) |
| `models/` | Pydantic models to validate the data received and returned |
| `routers/` | HTTP endpoints for products and orders |
| `services/` | Business logic, JSON serialization and custom errors |
| `tests/` | Quick checks for the data structures, storage, models and services |

## Prerequisites

To run this project, the following software is required:

- Python 3.10 or higher
- Git

## Installation and Configuration

### 1. Clone the repository

```bash
git clone <REPOSITORY_URL>
cd master-02-assignment-02-data-structure
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

On Windows, use `.venv\Scripts\activate` instead.

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file based on `.env.template`. Its content defines where the JSON files are stored:

```env
DATA_DIR = data
PRODUCTS_FILE = products.json
ORDERS_FILE = orders.json
```

### 5. Run the application

From the project root directory, execute:

```bash
python -m uvicorn main:app --reload
```

The interactive documentation is then available at `http://127.0.0.1:8000/docs`.

## Main Endpoints

| Method | Endpoint | Description | Success code |
|---|---|---|---|
| `GET` | `/` | Welcome message | 200 |
| `POST` | `/products` | Create a product | 201 |
| `GET` | `/products/{product_id}` | Retrieve a product by ID | 200 |
| `POST` | `/orders` | Create an order | 201 |
| `GET` | `/orders` | Retrieve all orders | 200 |
| `GET` | `/orders/{order_id}` | Retrieve an order by ID | 200 |
| `PATCH` | `/orders/{order_id}` | Update the items and/or the status of an order | 200 |
| `DELETE` | `/orders/{order_id}` | Delete an order | 204 |

Common error codes: `400` (nothing to update), `404` (product or order not found), `409` (not enough stock or status change not allowed) and `422` (invalid data).

## Data Structures

| Structure | Used for | Key | Main operations |
|---|---|---|---|
| Binary Search Tree | Products | Product ID | `insert`, `search`, `in_order`, `delete` |
| Singly linked list | Orders | Order ID | `append`, `find`, `update`, `remove`, `traverse` |

Each order stores only the product IDs and quantities. When an order is retrieved, the details of every product (name, unit price and subtotal) are looked up in the BST.

## Business Rules

### Stock

- Creating an order discounts the stock of each product. If a product does not exist (`404`) or there is not enough stock (`409`), nothing is modified.
- Editing the items of an order applies only the difference between the previous and the new quantities.
- Cancelling an order returns all its stock.
- Deleting an order that is not cancelled returns its stock. Deleting a cancelled order does not return it again.

### Order status

Every order starts as `pending`. The allowed transitions are:

```text
pending ──→ shipped ──→ delivered
   │          │
   └── cancelled 
```

- `delivered` and `cancelled` are final statuses.
- Items can only be edited while the order is `pending`.

## Data Persistence

Products and orders are saved in `data/products.json` and `data/orders.json` after every change, and loaded back into the BST and the linked list when the server starts. Files are written to a temporary file first and then renamed, so an interruption never leaves a half-written file.

## Running the Tests

From the project root directory, with the virtual environment activated:

```bash
python -m tests.test_bst
python -m tests.test_linked_list
python -m tests.test_storage
python -m tests.test_models
python -m tests.test_services
```

Each test prints a success message when all its checks pass. The storage and services tests use a temporary folder, so the real data files are never modified.

## Project Documentation

Detailed documentation covering the development process, project structure, testing and observations is available in:

`Orders_API_Documentation.md`

## Author

Alba Bigarella Martínez

Master's Degree in Web Application Development

Academic Year 2026–2027
