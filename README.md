# 🍕 SwiftBite — Food Delivery DBMS Project

A fully interactive food delivery database management system built with **Streamlit + MySQL**.

---

## 📁 Folder Structure

```
FoodDeliveryProject/
│
├── app.py                    ← Home dashboard (run this)
├── db.py                     ← MySQL connection & query helpers
├── requirements.txt          ← Python dependencies
├── README.md                 ← This file
│
├── .streamlit/
│   └── secrets.toml          ← ⚠️ Add your MySQL password here
│
├── pages/
│   ├── 1_Menu.py             ← Browse, add, edit, delete menu items
│   ├── 2_Orders.py           ← Place orders, track status, payments
│   ├── 3_Customers.py        ← Manage customers, view order history
│   ├── 4_Restaurants.py      ← Manage restaurants, view menus
│   └── 5_Reviews.py          ← Write and manage reviews
│
└── database/
    └── FoodDeliveryDB.sql    ← Full database schema + seed data
```

---

## ⚙️ Setup Instructions

### Step 1 — Import the Database

Open MySQL Workbench or terminal and run:

```bash
mysql -u root -p < database/FoodDeliveryDB.sql
```

Or open `database/FoodDeliveryDB.sql` in MySQL Workbench and execute it.

---

### Step 2 — Set Your MySQL Password

Edit `.streamlit/secrets.toml`:

```toml
DB_HOST     = "localhost"
DB_USER     = "root"
DB_PASSWORD = "your_actual_password"
DB_NAME     = "FoodDeliveryDB"
```

---

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4 — Run the App

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**

---

## 🖥️ Pages & Features

| Page           | Features |
|----------------|----------|
| 🏠 Dashboard   | Live metrics: customers, orders, revenue, top restaurants |
| 🍔 Menu        | Browse with filters, card view, add/edit/delete items |
| 📦 Orders      | Expandable order cards, place orders, update status, record payments |
| 👤 Customers   | View all, order history, itemised bills, add/edit/delete |
| 🏪 Restaurants | City/rating filters, review summary, add/edit/delete |
| ⭐ Reviews     | Card view, star filter, write review, edit/delete |

---

## 🗄️ Database Summary

- **9 Tables:** Customer, Restaurant, Category, Delivery_Partner, Menu_Item, Orders, Order_Item, Payment, Review
- **3 Views:** Order_Summary, Restaurant_Review_Summary, Customer_Order_History
- **1 Stored Procedure:** PlaceOrder()
- **1 Trigger:** after_payment_insert
- **Normalization:** UNF → 1NF → 2NF → 3NF

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Python)
- **Database:** MySQL 8.0
- **Libraries:** mysql-connector-python, pandas
