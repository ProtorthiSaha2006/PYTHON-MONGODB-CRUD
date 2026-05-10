# 🛒 PYTHON-MONGODB-CRUD

A beginner-friendly command-line CRUD application built with **Python** and **MongoDB**. Manage product records interactively through a simple terminal menu — insert, search, update, delete, and sort products stored in a local MongoDB database.

---

## 👤 Author

**Protorthi Saha**

---

## 📋 Features

- Insert new product records (ID, Name, Price)
- Display all products stored in the database
- Search for a product by its ID
- Update the price of an existing product
- Delete a product by its ID
- Sort products by price in ascending or descending order

---

## 🛠️ Prerequisites

Make sure the following are installed on your system before running the project:

- [Python 3.x](https://www.python.org/downloads/)
- [MongoDB Community Server](https://www.mongodb.com/try/download/community)

---

## 📦 Installation

**1. Clone the repository** *(once uploaded to GitHub)*

```bash
git clone https://github.com/<your-username>/PYTHON-MONGODB-CRUD.git
cd PYTHON-MONGODB-CRUD
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

> `requirements.txt` contains:
> ```
> pymongo
> ```

**3. Start the MongoDB service**

On **Windows** (run Command Prompt as Administrator):
```bash
net start MongoDB
```

On **Linux**:
```bash
sudo systemctl start mongod
```

On **macOS**:
```bash
brew services start mongodb-community
```

---

## ▶️ Running the Program

```bash
python main.py
```

If MongoDB is running correctly, you will see:
```
Connected to MongoDB successfully!
```

---

## 🖥️ Menu Options

```
---- PRODUCT MANAGEMENT SYSTEM ----
1. Insert Record
2. Display Records
3. Search Record
4. Update Record
5. Delete Record
6. Sort Records
7. Exit
```

| Option | Description |
|--------|-------------|
| 1 | Add a new product with an integer ID, name, and price |
| 2 | Display all product records in the database |
| 3 | Find a product by its numeric ID |
| 4 | Update the price of a product by its ID |
| 5 | Delete a product record by its ID |
| 6 | Sort and display all products by price (ascending or descending) |
| 7 | Exit the program |

---

## 🗄️ Database Details

| Setting | Value |
|---------|-------|
| Host | `localhost` |
| Port | `27017` |
| Database | `newdb` |
| Collection | `products` |

Each document stored in MongoDB follows this structure:

```json
{
  "_id": "<ObjectId>",
  "ProdId": 101,
  "Name": "Laptop",
  "Price": 54999.99
}
```

---

## 📁 Project Structure

```
PYTHON-MONGODB-CRUD/
│
├── main.py              # Main application script
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## ⚠️ Error Handling

- If MongoDB is **not running**, the program exits immediately with a helpful error message instead of hanging indefinitely (connection timeout is set to 2 seconds).
- Invalid inputs such as entering text where a number is expected are caught gracefully without crashing.
- Searching, updating, or deleting a non-existent product ID returns a clear "not found" message.

---

## 🧑‍💻 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3 | Core programming language |
| MongoDB | NoSQL database for storing records |
| PyMongo | Python driver to connect and interact with MongoDB |

---

## 📝 License

This project is for personal learning purposes. Feel free to fork and experiment!
