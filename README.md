# SpendWise – Smart Personal Finance & Budget Management System

SpendWise is a web-based personal finance management application developed using Python and Django. It helps users manage their income, expenses, monthly budgets and financial activities through a simple and user-friendly dashboard.

## Features

- **User Authentication:** Register, log in and log out securely.
- **Dashboard:** View total income, expenses and available balance.
- **Transaction Management:** Add, edit and delete income and expense records.
- **Budget Management:** Create monthly budgets and track spending progress.
- **Monthly Reports:** Filter financial reports by month and year.
- **Expense Analytics:** Visualize category-wise expenses using charts.
- **CSV Export:** Download transaction records as CSV files.
- **User Profile:** Update username and email.
- **Data Privacy:** Users can access their own financial records.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |
| Chart.js | Financial charts |
| Git & GitHub | Version control |

## Project Structure

```text
SpendWise/
├── config/
├── core/
├── templates/
├── static/
├── .gitignore
├── requirements.txt
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SpendWise
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open this address in your browser:

`http://127.0.0.1:8000/`

## Future Improvements

- Deploy the application online.
- Add advanced financial analytics.
- Improve reporting and visualization.
- Add additional account and security features.

## Author

**Sailakshmi Polisetty**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/Sailakshmipolisetty

---

*SpendWise – Manage your money smarter. Build better financial habits.*

## 📸 Application Screenshots

### Dashboard
![SpendWise Dashboard](screenshots/dashboard.png)