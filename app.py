# RUN THIS ONE

import tkinter as tk
from common import window, db, connection_error, clear_window, add_title, add_button

import device_menu
import rule_menu
import customer_menu
import reporting_menu

# displays the main menu
def show_main_menu():
    clear_window()
    add_title("SmartHomeHub")
    add_button("Device and Event Management", lambda: device_menu.show(show_main_menu))
    add_button("Rule and Automation Management", lambda: rule_menu.show(show_main_menu))
    add_button("Customer and Subscription Management", lambda: customer_menu.show(show_main_menu))
    add_button("Reporting", lambda: reporting_menu.show(show_main_menu))

    if db is not None:
        status = "Connected to database"
    else:
        status = "Not connected to database:\n" + connection_error
    tk.Label(window, text=status, fg="gray", wraplength=450).pack(pady=30)


# starts/runs app
show_main_menu()
window.mainloop()   

# closes connection
if db is not None:
    db.close()
