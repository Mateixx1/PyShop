# PyShop 🛒

Console-based online shop in Python with login, register, shopping cart and admin panel.
All data is saved in `.txt` files.

**Author:** Trandafir Matei

## Features

**Client**
- Register and login (passwords are hashed with SHA-256)
- Change password
- View products, add to cart, remove from cart
- Checkout (stock updates automatically)
- Order history

**Admin** (default account: `admin` / `admin123`)
- Add new products
- View all orders
- Change password

## How to run

You only need Python 3. No extra packages required.

```bash
python3 main.py
```

The `.txt` files are created automatically on the first run.

To see everything that is saved:

```bash
python3 vezi_baza.py
```

## Project structure

| File | Description |
|---|---|
| `main.py` | Menus (`Magazin` class) and shopping cart (`Cos` class) |
| `conturi.py` | Register, login, change password (`Conturi` class) |
| `baza_de_date.py` | Products and orders (`Produs` and `BazaDeDate` classes) |
| `vezi_baza.py` | Prints the content of the `.txt` files |

## Data storage

| File | Format |
|---|---|
| `users.txt` | `username,hashed_password,admin` |
| `produse.txt` | `id,name,price,stock` |
| `comenzi.txt` | `id,username,products,total` |
