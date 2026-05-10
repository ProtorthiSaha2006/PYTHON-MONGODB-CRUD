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
git clone https://github.com/ProtorthiSaha2006/PYTHON-MONGODB-CRUD.git
cd PYTHON-MONGODB-CRUD
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

> `requirements.txt` contains:
> ```
> pymongo
> python-dotenv
> ```

---

## 🔐 Environment Variables

This project uses a `.env` file to keep your database configuration secure and out of the code.

Create a `.env` file in the root of the project folder with the following contents:

```env
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=your_database_name
```

> ⚠️ The `.env` file is listed in `.gitignore` and will **never be uploaded to GitHub**. Never share it publicly.

---

## ▶️ Running the Program

**1. Start the MongoDB service**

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

**2. Run the program**

```bash
python main.py
```

If MongoDB is running correctly, the menu will appear immediately.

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

Each document stored in MongoDB follows this structure:

```json
{
  "_id": "<ObjectId>",
  "ProdId": 101,
  "Name": "Laptop",
  "Price": 54999.99
}
```

The database and collection are configured via your `.env` file. The collection used is `products`.

---

## 📁 Project Structure

```
PYTHON-MONGODB-CRUD/
│
├── main.py              # Main application script with menu and CRUD functions
├── connection_db.py     # Database connection logic using environment variables
├── .env                 # Your local MongoDB credentials (never uploaded to GitHub)
├── .gitignore           # Ensures .env and other sensitive files are ignored
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## 🙈 .gitignore

The following are excluded from version control:

```
# Secrets
.env

# Python clutter
__pycache__/
*.py[cod]
.vscode/

# Environments
venv/
.env/
```

---

## ⚠️ Error Handling

- If MongoDB is **not running**, the program exits immediately with a helpful error message instead of hanging (connection timeout is set to 2 seconds).
- If the database connection returns `None`, the program exits safely before any operations are attempted.
- Invalid inputs such as entering text where a number is expected are caught gracefully without crashing.
- Searching, updating, or deleting a non-existent product ID returns a clear "not found" message.

---

## 🧑‍💻 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3 | Core programming language |
| MongoDB | NoSQL database for storing product records |
| PyMongo | Python driver to connect and interact with MongoDB |
| python-dotenv | Loads MongoDB credentials securely from `.env` file |

---

## 📝 License

This project is for personal learning purposes. Feel free to fork and experiment!
