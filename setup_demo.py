import bcrypt
import sqlite3
from datetime import datetime, timedelta

def setup_demo_account():
    conn = sqlite3.connect("minty.db")
    cur = conn.cursor()
    
    # Check if demo user already exists
    cur.execute("SELECT id FROM users WHERE username='demo'")
    existing_user = cur.fetchone()
    
    if existing_user:
        print("Demo account already exists!")
        user_id = existing_user[0]
    else:
        # Create demo user
        password = bcrypt.hashpw("demo123".encode(), bcrypt.gensalt())
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("demo", password))
        user_id = cur.lastrowid
        print("Demo user created: username='demo', password='demo123'")
        
        # Add default categories
        categories = ['Groceries', 'Transport', 'Entertainment', 'Utilities', 'Salary', 'Other']
        for cat in categories:
            cur.execute("INSERT INTO categories (user_id, name) VALUES (?, ?)", (user_id, cat))
        print(f"Added {len(categories)} default categories")
        
        # Add sample transactions for current month
        now = datetime.now()
        year = now.year
        month = now.month
        
        sample_transactions = [
            ('income', 3000, 'Salary', f'{year}-{month:02d}-01', 'Monthly salary'),
            ('expense', 250.50, 'Groceries', f'{year}-{month:02d}-05', 'Weekly groceries'),
            ('expense', 45.00, 'Transport', f'{year}-{month:02d}-06', 'Gas'),
            ('expense', 80.00, 'Entertainment', f'{year}-{month:02d}-10', 'Movie and dinner'),
            ('expense', 150.00, 'Utilities', f'{year}-{month:02d}-15', 'Electricity bill'),
            ('expense', 120.00, 'Groceries', f'{year}-{month:02d}-12', 'Grocery shopping'),
            ('expense', 30.00, 'Transport', f'{year}-{month:02d}-18', 'Uber rides'),
            ('expense', 60.00, 'Entertainment', f'{year}-{month:02d}-20', 'Concert tickets'),
            ('expense', 200.00, 'Groceries', f'{year}-{month:02d}-19', 'Monthly groceries'),
            ('expense', 25.00, 'Transport', f'{year}-{month:02d}-22', 'Bus pass'),
            ('income', 500, 'Salary', f'{year}-{month:02d}-25', 'Freelance work'),
        ]
        
        for trans in sample_transactions:
            cur.execute("""
                INSERT INTO transactions (user_id, type, amount, category, date, description)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user_id, trans[0], trans[1], trans[2], trans[3], trans[4]))
        
        print(f"Added {len(sample_transactions)} sample transactions")
        
        # Add sample budgets for current month
        sample_budgets = [
            ('Groceries', 600, f'{year}-{month:02d}'),
            ('Transport', 150, f'{year}-{month:02d}'),
            ('Entertainment', 200, f'{year}-{month:02d}'),
            ('Utilities', 200, f'{year}-{month:02d}'),
        ]
        
        for budget in sample_budgets:
            cur.execute("""
                INSERT INTO budgets (user_id, category, limit_amount, month)
                VALUES (?, ?, ?, ?)
            """, (user_id, budget[0], budget[1], budget[2]))
        
        print(f"Added {len(sample_budgets)} sample budgets")
    
    conn.commit()
    conn.close()
    
    print("\n" + "="*50)
    print("Demo account is ready!")
    print("="*50)
    print("Username: demo")
    print("Password: demo123")
    print("="*50)

if __name__ == "__main__":
    setup_demo_account()
