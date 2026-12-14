from common import clear_window, add_title, add_button
from common import show_table, search_table, ask_values, run_change
from common import add_from_form, remove_from_form, get_row, confirm_then_change



# SQL AND CONSTANTS

ALL_CUSTOMERS = "SELECT * FROM CUSTOMER"


CUSTOMER_SEARCH_FIELDS = [
    ("Customer ID", "CID", "exact"),
    ("Name", "NAME", "contains"),
    ("Address", "ADDRESS", "contains"),
    ("Email", "EMAIL", "contains"),
]

ADD_CUSTOMER = "INSERT INTO CUSTOMER (CID, NAME, ADDRESS, EMAIL) VALUES (%s, %s, %s, %s)"
UPDATE_CUSTOMER = "UPDATE CUSTOMER SET NAME = %s, ADDRESS = %s, EMAIL = %s WHERE CID = %s"
REMOVE_CUSTOMER = "DELETE FROM CUSTOMER WHERE CID = %s"
ONE_CUSTOMER = "SELECT * FROM CUSTOMER WHERE CID = %s"

REMOVE_WARNING = ("This also deletes all of the customer's hubs, devices, rules, "
                  "events and readings.\nAre you sure? This can't be undone.")

CUSTOMER_STATUS = """
    SELECT C.CID, C.NAME,
           COUNT(H.HID) AS HUBS,
           IFNULL(SUM(P.COST), 0) AS MONTHLY_COST,
           CASE WHEN COUNT(H.PID) > 0 THEN 'Active' ELSE 'Inactive' END AS STATUS
    FROM CUSTOMER C
    LEFT JOIN HUB H ON H.CID = C.CID
    LEFT JOIN PLAN P ON H.PID = P.PID
"""


CUSTOMER_STATUS_END = "GROUP BY C.CID, C.NAME ORDER BY C.CID"



ALL_PLANS = "SELECT * FROM PLAN"


SUBSCRIPTIONS = """
    SELECT C.CID, C.NAME, H.HID, H.LOCATION, H.DATE, P.PID, P.PNAME, P.COST
    FROM HUB H
    JOIN CUSTOMER C ON H.CID = C.CID
    LEFT JOIN PLAN P ON H.PID = P.PID
"""

ADD_HUB = "INSERT INTO HUB (HID, LOCATION, DATE, PID, CID) VALUES (%s, %s, %s, %s, %s)"
CHANGE_PLAN = "UPDATE HUB SET PID = %s WHERE HID = %s"
CANCEL_PLAN = "UPDATE HUB SET PID = NULL WHERE HID = %s"







# HELPER FUNCTIONS

def update_customer_row(row):
    customer_id = row[0]
    values = ask_values("Update Customer " + str(customer_id), ["Name", "Address", "Email"],
                        row[1:])   
    if values is None:
        return
    name, address, email = values
    run_change(UPDATE_CUSTOMER, (name, address, email, customer_id))   


def delete_customer_row(row):
    customer_id = row[0]
    confirm_then_change("Remove Customer " + str(customer_id), REMOVE_WARNING,
                        REMOVE_CUSTOMER, (customer_id,))






#  BUTTONS

def view_all_customers():
    show_table("All Customers", ALL_CUSTOMERS,
               on_update=update_customer_row, on_delete=delete_customer_row)


def search_customers():
    search_table("Search Customers", ALL_CUSTOMERS, CUSTOMER_SEARCH_FIELDS,
                 on_update=update_customer_row, on_delete=delete_customer_row)


def add_customer():
    add_from_form("Add a Customer", ["Customer ID", "Name", "Address", "Email"], ADD_CUSTOMER)


def update_customer():
    
    values = ask_values("Update a Customer", ["Customer ID to update"])
    if values is None:
        return
    row = get_row(ONE_CUSTOMER, values)
    if row is None:
        return
    update_customer_row(row)


def remove_customer():
    remove_from_form("Remove a Customer", ["Customer ID"], REMOVE_CUSTOMER, REMOVE_WARNING)


def show_customer_status():
    search_table("Customer Status", CUSTOMER_STATUS,
                 [("Customer ID (blank for all)", "C.CID", "exact")],
                 CUSTOMER_STATUS_END)




def view_all_plans():
    show_table("All Plans", ALL_PLANS)


def view_subscriptions():
    search_table("Subscriptions", SUBSCRIPTIONS,
                 [("Customer ID (blank for all)", "C.CID", "exact")],
                 "ORDER BY C.CID, H.HID")


def add_subscription():
    
    add_from_form("New Subscription (Add a Hub)",
                  ["Hub ID", "Location", "Start date (YYYY-MM-DD)", "Plan ID", "Customer ID"],
                  ADD_HUB)


def change_plan():
    values = ask_values("Change a Hub's Plan", ["Hub ID", "New plan ID"])
    if values is None:
        return
    hub_id, plan_id = values
    run_change(CHANGE_PLAN, (plan_id, hub_id))


def cancel_subscription():
    
    
    remove_from_form("Cancel a Subscription", ["Hub ID"], CANCEL_PLAN)



# MENU


def show(go_back):
    clear_window()
    add_title("Customer and Subscription Management")

    add_button("View all customers", view_all_customers)
    add_button("Search customers", search_customers)
    add_button("Add a customer", add_customer)
    add_button("Update a customer", update_customer)
    add_button("Remove a customer", remove_customer)
    add_button("Show customer status", show_customer_status)
    add_button("Manage subscriptions", lambda: show_subscription_menu(go_back))

    add_button("Back", go_back)


def show_subscription_menu(go_back):
    clear_window()
    add_title("Manage Subscriptions")

    add_button("View all plans", view_all_plans)
    add_button("View subscriptions", view_subscriptions)
    add_button("New subscription (add a hub)", add_subscription)
    add_button("Change a hub's plan", change_plan)
    add_button("Cancel a subscription", cancel_subscription)

    
    add_button("Back", lambda: show(go_back))