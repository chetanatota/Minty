# Minty - Personal Finance Tracker

A beautiful and intuitive personal finance tracking application built with Flask and vanilla JavaScript.

## Features

- 💰 **Transaction Management** - Track income and expenses with detailed categorization
- 📊 **Visual Analytics** - Interactive charts showing spending by category
- 🎯 **Budget Tracking** - Set monthly budgets and get alerts when approaching limits
- 📁 **Custom Categories** - Create and manage your own expense categories
- 🔍 **Advanced Filtering** - Filter transactions by type, category, and date range
- 🌓 **Dark Mode Support** - Automatic dark mode based on system preferences
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile devices

## Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** Vanilla JavaScript, HTML5, CSS3
- **Charts:** Chart.js
- **Authentication:** bcrypt password hashing

## Installation

1. Clone the repository:
```bash
git clone https://github.com/chetanatota/Minty.git
cd Minty
```

2. Install Python dependencies:
```bash
pip install flask flask-cors bcrypt
```

3. Set up the demo account (optional):
```bash
python setup_demo.py
```

4. Run the Flask server:
```bash
python app.py
```

5. Open `index.html` in your web browser

## Demo Account

- **Username:** demo
- **Password:** demo123

The demo account comes pre-loaded with sample transactions, categories, and budgets.

## Usage

1. **Sign Up / Login** - Create a new account or use the demo credentials
2. **Dashboard** - View your financial overview with income, expenses, and savings
3. **Add Transaction** - Record new income or expenses
4. **Transactions** - View and manage all your transactions with filtering options
5. **Categories** - Create and manage custom categories
6. **Budgets** - Set monthly spending limits and track your progress

## Project Structure

```
Minty/
├── app.py              # Flask backend API
├── index.html          # Frontend application
├── setup_demo.py       # Demo account setup script
├── minty.db           # SQLite database (auto-generated)
└── README.md          # Project documentation
```

## API Endpoints

### Authentication
- `POST /signup` - Create new user account
- `POST /login` - User login

### Transactions
- `GET /transactions/<user_id>` - Get all transactions
- `POST /add_transaction` - Add new transaction
- `PUT /update_transaction/<id>` - Update transaction
- `DELETE /delete_transaction/<id>` - Delete transaction

### Categories
- `GET /categories/<user_id>` - Get all categories
- `POST /add_category` - Add new category
- `PUT /edit_category/<id>` - Update category
- `DELETE /delete_category/<id>` - Delete category

### Budgets
- `GET /budgets/<user_id>` - Get all budgets
- `POST /add_budget` - Add new budget
- `PUT /update_budget/<id>` - Update budget
- `DELETE /delete_budget/<id>` - Delete budget

### Analytics
- `GET /analytics/<user_id>` - Get financial analytics

## Design System

Minty uses a comprehensive design system with:
- Teal-based color palette
- Consistent spacing and typography
- Smooth animations and transitions
- Accessible form controls
- Professional shadows and borders

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Created by Chetan Atota

## Acknowledgments

- Design inspired by modern fintech applications
- Chart.js for beautiful data visualizations
- Flask for the robust backend framework
