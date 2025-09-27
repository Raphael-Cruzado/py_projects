# 💵 Expense Tracker (CLI App)

A simple Python command-line app to track your expenses.  
You can add expenses, view them, and see totals — all from your terminal.

---

## 📝 How the App Works

1. **Show Menu**
   ```
   1. View all expenses
   2. Add a new expense
   3. View total spent
   4. View expenses by category
   5. Exit
   ```

2. **User Chooses an Option**
   - **1 → View all expenses**  
     - Shows each expense with amount, category, and date  
   - **2 → Add a new expense**  
     - Asks for amount, category, and (optional) date  
   - **3 → View total spent**  
     - Calculates and displays the sum of all expenses  
   - **4 → View expenses by category**  
     - Groups expenses by category (e.g., Food, Transport, Entertainment)  
   - **5 → Exit**  
     - Saves data and closes the program  

3. **Data Storage**
   - Expenses are saved in a `expenses.json` or `expenses.csv` file  
   - Each entry looks like:  
     ```json
     {
       "amount": 15.50,
       "category": "Food",
       "date": "2025-09-18"
     }
     ```

4. **Repeat Until Exit**
   - After each action, the menu shows again until the user exits

---

## 💡 Optional Features
- **Monthly summary** (how much spent in September, October, etc.)  
- **Highest/lowest expense** report  
- **Sorting** expenses by date or amount  
- **Export to CSV** for use in Excel/Google Sheets  

---

👉 This will train you on **numbers, dates, and file storage**, which are all core Python skills for real projects.
