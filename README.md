# 🚀 Smart Asset Maintenance & Ticketing System

A centralized web-based Asset Management System that helps organizations efficiently manage assets, maintenance requests, technician assignments, and maintenance analytics. The system also incorporates a Machine Learning model to predict asset failure risk, enabling proactive maintenance planning.


## 📌 Features

- 🔐 User Authentication
- 🏢 Project & Asset Management
- 🎫 Maintenance Ticket Creation & Tracking
- 🔒 Server-side Role Checks & Password Hashing
- 📊 Maintenance Cost & Downtime Analytics
- ⚠️ Asset Risk Prediction using Machine Learning
- 📈 Interactive Dashboard
- 🗂️ Centralized Asset Database


## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- PHP

### Database
- MySQL

### Machine Learning
- Python
- Scikit-learn (Random Forest)
- Pandas
- NumPy



## 📂 Project Structure

```text
├── ASSETMANGPRJ/
│   ├── api/                 # PHP API files (login, logout, assets, projects, tickets, risk)
│   ├── images/
│   ├── *.html, style.css    # Pages and dashboards
│   ├── auth.php             # Sessions and role checks
│   ├── config.php           # Database configuration
│   ├── predict_risk.py      # Machine learning model
│   ├── asset_maintenance_dataset.csv
│   └── asset_mang.sql       # Database schema and sample data
├── deploy/setup.sh          # Ubuntu server setup
├── tests/test_api.py        # API tests
└── README.md
```


## 👥 User Roles

### 👑 Admin
- Manage projects
- Register assets
- Create maintenance tickets

### 📋 PMO
- Monitor maintenance activities
- Track ticket status
- View reports and dashboards
- Dispatch Tickets

### 👨‍🔧 Technician
- View assigned tickets
- Update maintenance status
- Record repair cost


## 🤖 Machine Learning Module

The system includes a predictive maintenance model that estimates the likelihood of asset failure based on historical maintenance data.

### Prediction Factors

- Asset Age
- Number of Previous Breakdowns
- Downtime Duration
- Maintenance Cost

The model predicts a risk level of Low, Medium or High.

The model helps organizations schedule preventive maintenance before failures occur.


## 📊 Analytics

The dashboard provides insights such as:

- Total Assets
- Active Tickets
- Completed Maintenance
- Maintenance Cost
- Asset Downtime
- Risk Prediction Results


## 🗄️ Database

Database schema is provided in:

```
asset_mang.sql
```

Import this file into MySQL before running the application.

---

## ▶️ Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/pavithra168/Smart-Asset-Maintenance-and-Ticketing-System.git
```

### 2. Set up the database

Create a MySQL database named `asset_mang` and import `ASSETMANGPRJ/asset_mang.sql`.

### 3. Configure the database

The defaults in `config.php` suit XAMPP. Otherwise set `DB_HOST`, `DB_NAME`, `DB_USER` and `DB_PASS`.

### 4. Start the server

With XAMPP/WAMP, copy the project into `htdocs`, start Apache and MySQL, and install the Python packages (`pip install pandas scikit-learn`). Then open:

```
http://localhost/Smart-Asset-Maintenance-and-Ticketing-System/ASSETMANGPRJ/
```

Sample logins for local testing only: `admin@example.com` / `admin123`, `pmo@example.com` / `pmo123`, `tech@example.com` / `tech123`. Passwords are stored hashed.


## Tests

With PHP and MySQL/MariaDB running:

```bash
pip install pytest requests pandas scikit-learn
python -m pytest tests
```

The tests use a separate `asset_test` database.

## Deploy (Ubuntu 24.04, for example AWS EC2)

```bash
sudo bash deploy/setup.sh
```

The script prints new login passwords once.


## 🎯 Future Improvements

- Email notifications
- Real-time ticket updates
- QR Code based asset management
- HTTPS on the deployed server
- Technician assignment
- Advanced predictive maintenance models
- Mobile application


## 👩‍💻 Authors

**Kalyani J**,
**Pavithra Praveen**

Integrated MCA Students,
Amrita Vishwa Vidyapeetham


## 📄 License

This project is developed for academic and learning purposes.
