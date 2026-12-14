# Personal Expense Tracking System

A web-based personal finance management application developed using Python and Django. It helps users track income and expenses, manage monthly budgets, monitor spending patterns, and view financial summaries through an interactive dashboard.

## Features

- **User Authentication:** User registration, login, and logout.
- **Interactive Dashboard:** View total income, expenses, and available balance.
- **Transaction Management:** Add, edit, and delete income and expense transactions.
- **Budget Management:** Set monthly budgets and monitor spending progress.
- **Monthly Reports:** View monthly financial summaries and category-wise expenses.
- **Expense Analytics:** Visualize spending patterns through interactive charts.
- **CSV Export:** Export transaction records for further analysis.
- **Profile Management:** Update username and email address.

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript
- Bootstrap
- Chart.js

## Application Screenshots

### Dashboard

![Expense Tracker Dashboard](screenshots/dashboard.png)

## Installation and Setup

### Prerequisites

- Python installed on your system
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/Sailakshmipolisetty/Personal-Expense-Tracking-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Personal-Expense-Tracking-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root and configure the Django `SECRET_KEY` according to your project settings.

Do not upload your `.env` file or secret key to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

`http://127.0.0.1:8000/`

## Future Enhancements

- Advanced financial analytics.
- Additional report formats.
- Improved dashboard customization.

## Author

**Sailakshmi Polisetty**

GitHub: [Sailakshmipolisetty](https://github.com/Sailakshmipolisetty)

Project Repository: [Personal Expense Tracking System](https://github.com/Sailakshmipolisetty/Personal-Expense-Tracking-System)