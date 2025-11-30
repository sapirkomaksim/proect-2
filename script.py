import pandas as pd
import os

FILENAME = "prog.xlsx"
# Додати бюджет
def load_budget():
    if os.path.exists(FILENAME):
        df = pd.read_excel(FILENAME)
    else:
        df = pd.DataFrame(columns=["Місяць", "Дохід", "Витрати"])
    return df
# Додати запис
def add_entry(df):
    """Додає рядок у DataFrame і зберігає у файл."""
    print("\nДодавання нового запису:")
    month = input("Введіть місяць: ")
    
    try:
        income = int(input("Введіть дохід: "))
        expenses = int(input("Введіть витрати: "))
    except ValueError:
        print("Помилка! Введіть числові значення.")
        return df
    new_row = pd.DataFrame({
        "Місяць": [month], 
        "Дохід": [income], 
        "Витрати": [expenses]
    })
    df = pd.concat([df, new_row], ignore_index=True)
    try:
        df.to_excel(FILENAME, index=False)
        print("Запис додано та збережено!")
    except PermissionError:
        print("⚠️ Помилка: Закрийте файл Excel перед записом!")
    
    return df
# вивести історію
def show_history(df):

    print("\nІсторія бюджету:")
    if df.empty:
        print("Історія порожня.")
        return

    for index, row in df.iterrows():
        balance = row['Дохід'] - row['Витрати']
        print(f"{row['Місяць']} — дохід {row['Дохід']}, витрати {row['Витрати']}, залишок {balance}")
# максимальні витрати
def find_max_expenses(df):
    print("\nСтатистика:")
    if df.empty:
        print("Немає даних.")
        return
    max_idx = df['Витрати'].idxmax()
    max_row = df.loc[max_idx]

    print(f"Місяць з найбільшими витратами: {max_row['Місяць']} ({max_row['Витрати']} грн)")

def main():
    df = load_budget()

    while True:
        print("\nМЕНЮ")
        print("1. Додати дані")
        print("2. Переглянути історію")
        print("3. Максимальні витрати")
        print("4. Вихід")
        
        choice = input("Ваш вибір: ")

        if choice == '1':
            df = add_entry(df)
        elif choice == '2':
            show_history(df)
        elif choice == '3':
            find_max_expenses(df)
        elif choice == '4':
            print("До побачення!")
            break
        else:
            print("Невірний вибір.")

if __name__ == "__main__":
    main()