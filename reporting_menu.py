from common import clear_window, add_title, add_button, show_table


# SQL
# total number of events per device category per month.
EVENTS_PER_CATEGORY_PER_MONTH = """
    SELECT D.CATEGORY,
           YEAR(E.TIMESTAMP) AS YEAR,
           MONTH(E.TIMESTAMP) AS MONTH,
           COUNT(*) AS EVENTS
    FROM EVENT E
    JOIN DEVICE D ON E.DID = D.DID
    GROUP BY D.CATEGORY, YEAR(E.TIMESTAMP), MONTH(E.TIMESTAMP)
    ORDER BY YEAR, MONTH, D.CATEGORY
"""

# average number of readings per device.
AVERAGE_READINGS = """
    SELECT COUNT(R.READID) AS TOTAL_READINGS,
           COUNT(DISTINCT D.DID) AS DEVICES,
           ROUND(COUNT(R.READID) / COUNT(DISTINCT D.DID), 2) AS AVG_READINGS_PER_DEVICE
    FROM DEVICE D
    LEFT JOIN READING R ON R.DID = D.DID
"""

# top 10 devices generating the most events.
TOP_10_DEVICES = """
    SELECT D.DID, D.DEVNAME, D.CATEGORY, COUNT(E.EID) AS EVENTS
    FROM DEVICE D
    JOIN EVENT E ON E.DID = D.DID
    GROUP BY D.DID, D.DEVNAME, D.CATEGORY
    ORDER BY EVENTS DESC
    LIMIT 10
"""

# customers with the highest monthly cost.
HIGHEST_MONTHLY_COST = """
    SELECT C.CID, C.NAME, COUNT(H.HID) AS HUBS, SUM(P.COST) AS MONTHLY_COST
    FROM CUSTOMER C
    JOIN HUB H ON H.CID = C.CID
    JOIN PLAN P ON H.PID = P.PID
    GROUP BY C.CID, C.NAME
    ORDER BY MONTHLY_COST DESC
    LIMIT 10
"""

# number of automation rules per customer.
RULES_PER_CUSTOMER = """
    SELECT C.CID, C.NAME, COUNT(R.RID) AS RULES
    FROM CUSTOMER C
    LEFT JOIN HUB H ON H.CID = C.CID
    LEFT JOIN RULE R ON R.HID = H.HID
    GROUP BY C.CID, C.NAME
    ORDER BY RULES DESC, C.CID
"""


# buttons

def events_per_category_per_month():
    show_table("Events per Device Category per Month", EVENTS_PER_CATEGORY_PER_MONTH)


def average_readings():
    show_table("Average Readings per Device", AVERAGE_READINGS)


def top_10_devices():
    show_table("Top 10 Devices by Events", TOP_10_DEVICES)


def highest_monthly_cost():
    show_table("Customers with the Highest Monthly Cost", HIGHEST_MONTHLY_COST)


def rules_per_customer():
    show_table("Automation Rules per Customer", RULES_PER_CUSTOMER)


# menu

def show(go_back):
    clear_window()
    add_title("Reporting")

    add_button("Events per device category per month", events_per_category_per_month)
    add_button("Average readings per device", average_readings)
    add_button("Top 10 devices by events", top_10_devices)
    add_button("Customers with highest monthly cost", highest_monthly_cost)
    add_button("Automation rules per customer", rules_per_customer)

    add_button("Back", go_back)