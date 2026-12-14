from common import clear_window, add_title, add_button
from common import show_table, search_table, ask_values, run_change
from common import add_from_form, remove_from_form, get_row, confirm_then_change

# SQL AND CONSTANTS
ALL_DEVICES = "SELECT * FROM DEVICE"

DEVICE_SEARCH_FIELDS = [
    ("Device ID", "DID", "exact"),
    ("Status", "STATUS", "exact"),
    ("Category", "CATEGORY", "contains"),
    ("Name", "DEVNAME", "contains"),
    ("Hub ID", "HID", "exact"),
]

ADD_DEVICE = """
    INSERT INTO DEVICE (DID, STATUS, CATEGORY, DEVNAME, HID)
    VALUES (%s, %s, %s, %s, %s)
"""

UPDATE_DEVICE = """
    UPDATE DEVICE
    SET STATUS = %s, CATEGORY = %s, DEVNAME = %s, HID = %s
    WHERE DID = %s
"""

REMOVE_DEVICE = "DELETE FROM DEVICE WHERE DID = %s"

ONE_DEVICE = "SELECT * FROM DEVICE WHERE DID = %s"

REMOVE_WARNING = ("This also deletes the device's events, readings, triggers and actions.\n"
                  "Are you sure? This can't be undone.")

DEVICE_STATUS = """
    SELECT D.DID, D.DEVNAME, D.STATUS, D.CATEGORY, H.HID, H.LOCATION
    FROM DEVICE D
    JOIN HUB H ON D.HID = H.HID
    ORDER BY D.STATUS, D.CATEGORY
"""


DEVICE_EVENTS = """
    SELECT E.EID, E.DID, D.DEVNAME, E.TIMESTAMP, E.DESCRIPTION
    FROM EVENT E
    JOIN DEVICE D ON E.DID = D.DID
"""




# HELPER FUNCTIONS

def update_device_row(row):
    device_id = row[0]
    values = ask_values("Update Device " + str(device_id),
                        ["Status (Online or Offline)", "Category", "Name", "Hub ID"],
                        row[1:])
    if values is None:
        return
    status, category, name, hub_id = values
    run_change(UPDATE_DEVICE, (status, category, name, hub_id, device_id))


def delete_device_row(row):
    device_id = row[0]
    confirm_then_change("Remove Device " + str(device_id), REMOVE_WARNING,
                        REMOVE_DEVICE, (device_id,))


# BUTTONS

def view_all_devices():
    show_table("All Devices", ALL_DEVICES,
               on_update=update_device_row, on_delete=delete_device_row)


def search_devices():
    search_table("Search Devices", ALL_DEVICES, DEVICE_SEARCH_FIELDS,
                 on_update=update_device_row, on_delete=delete_device_row)


def add_device():
    add_from_form("Add a Device", ["Device ID", "Status (Online or Offline)", "Category", "Name", "Hub ID"], ADD_DEVICE)


def update_device():
    values = ask_values("Update a Device", ["Device ID to update"])
    if values is None:
        return
    row = get_row(ONE_DEVICE, values)
    if row is None:
        return
    update_device_row(row)


def remove_device():
    remove_from_form("Remove a Device", ["Device ID"], REMOVE_DEVICE, REMOVE_WARNING)


def show_device_status():
    show_table("Device Status", DEVICE_STATUS)


def show_device_events():
    search_table("Events for a Device", DEVICE_EVENTS,
                 [("Device ID (blank for all)", "E.DID", "exact")],
                 "ORDER BY E.TIMESTAMP DESC")





# MENU

def show(go_back):
    clear_window()
    add_title("Device and Event Management")

    add_button("View all devices", view_all_devices)
    add_button("Search devices", search_devices)
    add_button("Add a device", add_device)
    add_button("Update a device", update_device)
    add_button("Remove a device", remove_device)
    add_button("Show device status", show_device_status)
    add_button("Show events for a device", show_device_events)

    add_button("Back", go_back)