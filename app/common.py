import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector
import config


# CONNECTS TO DATABASE
db = None
connection_error = ""

try:
    db = mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        autocommit=True,
    )
except mysql.connector.Error as err:
    connection_error = str(err)


# opens window
window = tk.Tk()
window.title("SmartHomeHub")
window.geometry("500x600")


# TKINTER HELPETS

def clear_window():
    for widget in window.winfo_children():
        widget.destroy()

def add_title(text):
    tk.Label(window, text=text, font=("Arial", 16)).pack(pady=20)

def add_button(text, command):
    tk.Button(window, text=text, width=35, command=command).pack(pady=4)


# generic query display function: shows a table of results, with optional Update/Delete buttons
def show_table(title, sql, values=(), on_update=None, on_delete=None):

    if db is None:
        messagebox.showerror("No database", "Not connected to the database.")
        return

    # run query and store results
    try:
        cursor = db.cursor()
        cursor.execute(sql, values)
        rows = cursor.fetchall()
        column_names = [col[0] for col in cursor.description]
        cursor.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Database error", str(err))
        return

    # open new display window
    popup = tk.Toplevel(window)
    popup.title(title)
    popup.geometry("700x400")
    tk.Label(popup, text=str(len(rows)) + " row(s)").pack(side="bottom")

    # creates table
    table = ttk.Treeview(popup, columns=column_names, show="headings")
    for name in column_names:
        table.heading(name, text=name)
        table.column(name, width=120)
    for i, row in enumerate(rows):
        table.insert("", "end", iid=str(i), values=row)

    # update/delete buttons functionality
    def use_selected_row(action):
        selected = table.focus()    
        if selected == "":
            messagebox.showwarning("No row selected", "Click a row in the table first.", parent=popup)
            return
        row = rows[int(selected)]
        action(row)
        # reload updated table
        popup.destroy()
        show_table(title, sql, values, on_update, on_delete)

    # creates update/delete buttons if specified
    if on_update is not None or on_delete is not None:
        button_row = tk.Frame(popup)
        button_row.pack(side="bottom", pady=5)
        if on_update is not None:
            tk.Button(button_row, text="Update selected", width=15,
                      command=lambda: use_selected_row(on_update)).pack(side="left", padx=5)
        if on_delete is not None:
            tk.Button(button_row, text="Delete selected", width=15,
                      command=lambda: use_selected_row(on_delete)).pack(side="left", padx=5)

    scrollbar = ttk.Scrollbar(popup, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    table.pack(fill="both", expand=True)


# opens form with one text box per label
def ask_values(title, labels, starting_values=None):
    popup = tk.Toplevel(window)
    popup.title(title)

    entries = []
    for i, label in enumerate(labels):
        tk.Label(popup, text=label).grid(row=i, column=0, padx=10, pady=5, sticky="e")
        entry = tk.Entry(popup, width=30)
        entry.grid(row=i, column=1, padx=10, pady=5)
        if starting_values is not None and starting_values[i] is not None:
            entry.insert(0, str(starting_values[i]))
        entries.append(entry)

    entries[0].focus()

    result = []

    def submit():
        for entry in entries:
            text = entry.get().strip()
            if text == "":
                result.append(None)
            else:
                result.append(text)
        popup.destroy()

    last_row = len(labels)
    tk.Button(popup, text="Submit", width=10, command=submit).grid(row=last_row, column=0, pady=10)
    tk.Button(popup, text="Cancel", width=10, command=popup.destroy).grid(row=last_row, column=1, pady=10)

    popup.grab_set()
    popup.wait_window()

    if result:
        return result
    return None


# shows a search form, then queries and shows results
def search_table(title, base_sql, fields, order_by="", on_update=None, on_delete=None):
    # base_sql: basic query before WHERE
    # fields:  list of (label, column, match) for each box
    # order_by: optional sql

    labels = [field[0] for field in fields]
    typed = ask_values(title, labels)
    if typed is None:   
        return

    # Build the WHERE part, one condition per box that was filled in
    conditions = []
    values = []
    for i in range(len(fields)):
        label, column, match = fields[i]
        text = typed[i]
        if text is None:
            continue
        if match == "exact":
            conditions.append(column + " = %s")
            values.append(text)
        else:   
            conditions.append(column + " LIKE %s")
            values.append("%" + text + "%")


    sql = base_sql
    if conditions:
        sql = sql + " WHERE " + " AND ".join(conditions)
    sql = sql + " " + order_by

    show_table(title + " - Results", sql, values, on_update, on_delete)


# getting a single row
def get_row(sql, values):

    if db is None:
        messagebox.showerror("No database", "Not connected to the database.")
        return None

    try:
        cursor = db.cursor()
        cursor.execute(sql, values)
        rows = cursor.fetchall()
        cursor.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Database error", str(err))
        return None

    if len(rows) == 0:
        messagebox.showwarning("Not found", "Nothing was found with that ID.")
        return None
    return rows[0]


# runs an INSERT, UPDATE or DELETE
def run_change(sql, values=()):
    if db is None:
        messagebox.showerror("No database", "Not connected to the database.")
        return

    try:
        cursor = db.cursor()
        cursor.execute(sql, values)
        count = cursor.rowcount   
        cursor.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Database error", str(err))
        return

    if count == 0:
        messagebox.showwarning("Nothing changed",
                               "No rows were changed. Either the ID doesn't exist, "
                               "or the new values were the same as the old ones.")
    else:
        messagebox.showinfo("Done", str(count) + " row(s) changed.")

# asks for values, then runs an INSERT with them
def add_from_form(title, labels, sql):

    values = ask_values(title, labels)
    if values is None:   
        return
    run_change(sql, values)

# asks for values, confirms, then runs a delete with them
def remove_from_form(title, labels, sql, warning="Are you sure? This can't be undone."):

    values = ask_values(title, labels)
    if values is None:
        return
    if None in values:
        messagebox.showwarning("Missing value", "Please fill in every box.")
        return
    confirm_then_change(title, warning, sql, values)


def confirm_then_change(title, warning, sql, values):
    if messagebox.askyesno(title, warning):
        run_change(sql, values)