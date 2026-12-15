from common import clear_window, add_title, add_button
from common import show_table, search_table, ask_values, run_change
from common import add_from_form, remove_from_form, get_row, confirm_then_change


# SQL AND CONSTANTS

ALL_RULES = "SELECT * FROM RULE"

RULE_SEARCH_FIELDS = [
    ("Rule ID", "RID", "exact"),
    ("Rule name", "RNAME", "contains"),
    ("Hub ID", "HID", "exact"),
]

ADD_RULE = "INSERT INTO RULE (RID, RNAME, HID) VALUES (%s, %s, %s)"
UPDATE_RULE = "UPDATE RULE SET RNAME = %s, HID = %s WHERE RID = %s"
REMOVE_RULE = "DELETE FROM RULE WHERE RID = %s"
ONE_RULE = "SELECT * FROM RULE WHERE RID = %s"

RULES_WITH_CUSTOMER = """
    SELECT C.CID, C.NAME, R.RID, R.RNAME, H.HID, H.LOCATION
    FROM RULE R
    JOIN HUB H ON R.HID = H.HID
    JOIN CUSTOMER C ON H.CID = C.CID
"""


ALL_TRIGGERS = """
    SELECT T.TID, T.`CONDITION`, T.DID, D.DEVNAME
    FROM `TRIGGER` T
    JOIN DEVICE D ON T.DID = D.DID
"""

ADD_TRIGGER = "INSERT INTO `TRIGGER` (TID, `CONDITION`, DID) VALUES (%s, %s, %s)"
UPDATE_TRIGGER = "UPDATE `TRIGGER` SET `CONDITION` = %s, DID = %s WHERE TID = %s"
REMOVE_TRIGGER = "DELETE FROM `TRIGGER` WHERE TID = %s"
ONE_TRIGGER = ALL_TRIGGERS + " WHERE T.TID = %s"

TRIGGERS_FOR_RULES = """
    SELECT R.RID, R.RNAME, T.TID, T.`CONDITION`, D.DEVNAME
    FROM IS_ACTIVATED_BY IA
    JOIN RULE R ON IA.RID = R.RID
    JOIN `TRIGGER` T ON IA.TID = T.TID
    JOIN DEVICE D ON T.DID = D.DID
"""

LINK_TRIGGER = "INSERT INTO IS_ACTIVATED_BY (TID, RID) VALUES (%s, %s)"
UNLINK_TRIGGER = "DELETE FROM IS_ACTIVATED_BY WHERE TID = %s AND RID = %s"

ALL_ACTIONS = """
    SELECT A.AID, A.ACTIONTYPE, A.DID, D.DEVNAME
    FROM ACTION A
    JOIN DEVICE D ON A.DID = D.DID
"""

ADD_ACTION = "INSERT INTO ACTION (AID, ACTIONTYPE, DID) VALUES (%s, %s, %s)"
UPDATE_ACTION = "UPDATE ACTION SET ACTIONTYPE = %s, DID = %s WHERE AID = %s"
REMOVE_ACTION = "DELETE FROM ACTION WHERE AID = %s"
ONE_ACTION = ALL_ACTIONS + " WHERE A.AID = %s"

ACTIONS_FOR_RULES = """
    SELECT R.RID, R.RNAME, A.AID, A.ACTIONTYPE, D.DEVNAME
    FROM EXECUTES EX
    JOIN RULE R ON EX.RID = R.RID
    JOIN ACTION A ON EX.AID = A.AID
    JOIN DEVICE D ON A.DID = D.DID
"""

LINK_ACTION = "INSERT INTO EXECUTES (AID, RID) VALUES (%s, %s)"
UNLINK_ACTION = "DELETE FROM EXECUTES WHERE AID = %s AND RID = %s"


# HELPER FUNCTIONS

def update_rule_row(row):
    rule_id = row[0]
    values = ask_values("Update Rule " + str(rule_id), ["Rule name", "Hub ID"],
                        row[1:])
    if values is None:
        return
    name, hub_id = values
    run_change(UPDATE_RULE, (name, hub_id, rule_id))


def delete_rule_row(row):
    rule_id = row[0]
    confirm_then_change("Remove Rule " + str(rule_id),
                        "Are you sure? This can't be undone.", REMOVE_RULE, (rule_id,))





def update_trigger_row(row):
    trigger_id = row[0]
    values = ask_values("Update Trigger " + str(trigger_id), ["Condition", "Device ID"],
                        row[1:3])   
    if values is None:
        return
    condition, device_id = values
    run_change(UPDATE_TRIGGER, (condition, device_id, trigger_id))


def delete_trigger_row(row):
    trigger_id = row[0]
    confirm_then_change("Remove Trigger " + str(trigger_id),
                        "Are you sure? This can't be undone.", REMOVE_TRIGGER, (trigger_id,))






def unlink_trigger_row(row):
    rule_id = row[0]
    trigger_id = row[2]
    confirm_then_change("Unlink Trigger " + str(trigger_id) + " from Rule " + str(rule_id),
                        "Unlink this trigger from this rule?\n(The trigger and rule themselves are kept.)",
                        UNLINK_TRIGGER, (trigger_id, rule_id))





def update_action_row(row):
    action_id = row[0]
    values = ask_values("Update Action " + str(action_id), ["Action type", "Device ID"],
                        row[1:3])   
    if values is None:
        return
    action_type, device_id = values
    run_change(UPDATE_ACTION, (action_type, device_id, action_id))


def delete_action_row(row):
    action_id = row[0]
    confirm_then_change("Remove Action " + str(action_id),
                        "Are you sure? This can't be undone.", REMOVE_ACTION, (action_id,))






def unlink_action_row(row):
    rule_id = row[0]
    action_id = row[2]
    confirm_then_change("Unlink Action " + str(action_id) + " from Rule " + str(rule_id),
                        "Unlink this action from this rule?\n(The action and rule themselves are kept.)",
                        UNLINK_ACTION, (action_id, rule_id))



#  BUTTONS




def view_all_rules():
    show_table("All Rules", ALL_RULES,
               on_update=update_rule_row, on_delete=delete_rule_row)


def search_rules():
    search_table("Search Rules", ALL_RULES, RULE_SEARCH_FIELDS,
                 on_update=update_rule_row, on_delete=delete_rule_row)


def add_rule():
    add_from_form("Add a Rule", ["Rule ID", "Rule name", "Hub ID"], ADD_RULE)


def update_rule():
    
    values = ask_values("Update a Rule", ["Rule ID to update"])
    if values is None:
        return
    row = get_row(ONE_RULE, values)
    if row is None:
        return
    update_rule_row(row)


def remove_rule():
    remove_from_form("Remove a Rule", ["Rule ID"], REMOVE_RULE)


def show_rules_for_customer():
    search_table("Rules for a Customer", RULES_WITH_CUSTOMER,
                 [("Customer ID (blank for all)", "C.CID", "exact")],
                 "ORDER BY C.CID, R.RID")




def view_all_triggers():
    show_table("All Triggers", ALL_TRIGGERS,
               on_update=update_trigger_row, on_delete=delete_trigger_row)


def view_triggers_for_rule():
    
    search_table("Triggers for a Rule", TRIGGERS_FOR_RULES,
                 [("Rule ID (blank for all)", "R.RID", "exact")],
                 "ORDER BY R.RID, T.TID",
                 on_delete=unlink_trigger_row)


def add_trigger():
    add_from_form("Add a Trigger", ["Trigger ID", "Condition", "Device ID"], ADD_TRIGGER)


def update_trigger():
    values = ask_values("Update a Trigger", ["Trigger ID to update"])
    if values is None:
        return
    row = get_row(ONE_TRIGGER, values)
    if row is None:
        return
    update_trigger_row(row)


def remove_trigger():
    remove_from_form("Remove a Trigger", ["Trigger ID"], REMOVE_TRIGGER)


def link_trigger():
    add_from_form("Link a Trigger to a Rule", ["Trigger ID", "Rule ID"], LINK_TRIGGER)


def unlink_trigger():
    remove_from_form("Unlink a Trigger from a Rule", ["Trigger ID", "Rule ID"], UNLINK_TRIGGER)




def view_all_actions():
    show_table("All Actions", ALL_ACTIONS,
               on_update=update_action_row, on_delete=delete_action_row)


def view_actions_for_rule():
    
    search_table("Actions for a Rule", ACTIONS_FOR_RULES,
                 [("Rule ID (blank for all)", "R.RID", "exact")],
                 "ORDER BY R.RID, A.AID",
                 on_delete=unlink_action_row)


def add_action():
    add_from_form("Add an Action", ["Action ID", "Action type", "Device ID"], ADD_ACTION)


def update_action():
    values = ask_values("Update an Action", ["Action ID to update"])
    if values is None:
        return
    row = get_row(ONE_ACTION, values)
    if row is None:
        return
    update_action_row(row)


def remove_action():
    remove_from_form("Remove an Action", ["Action ID"], REMOVE_ACTION)


def link_action():
    add_from_form("Link an Action to a Rule", ["Action ID", "Rule ID"], LINK_ACTION)


def unlink_action():
    remove_from_form("Unlink an Action from a Rule", ["Action ID", "Rule ID"], UNLINK_ACTION)



# MENU


def show(go_back):
    clear_window()
    add_title("Rule and Automation Management")

    add_button("View all rules", view_all_rules)
    add_button("Search rules", search_rules)
    add_button("Add a rule", add_rule)
    add_button("Update a rule", update_rule)
    add_button("Remove a rule", remove_rule)
    add_button("Show rules for a customer", show_rules_for_customer)
    
    
    add_button("Manage triggers", lambda: show_trigger_menu(go_back))
    add_button("Manage actions", lambda: show_action_menu(go_back))

    add_button("Back", go_back)


def show_trigger_menu(go_back):
    clear_window()
    add_title("Manage Triggers")

    add_button("View all triggers", view_all_triggers)
    add_button("View triggers for a rule", view_triggers_for_rule)
    add_button("Add a trigger", add_trigger)
    add_button("Update a trigger", update_trigger)
    add_button("Remove a trigger", remove_trigger)
    add_button("Link a trigger to a rule", link_trigger)
    add_button("Unlink a trigger from a rule", unlink_trigger)

    
    add_button("Back", lambda: show(go_back))


def show_action_menu(go_back):
    clear_window()
    add_title("Manage Actions")

    add_button("View all actions", view_all_actions)
    add_button("View actions for a rule", view_actions_for_rule)
    add_button("Add an action", add_action)
    add_button("Update an action", update_action)
    add_button("Remove an action", remove_action)
    add_button("Link an action to a rule", link_action)
    add_button("Unlink an action from a rule", unlink_action)

    
    add_button("Back", lambda: show(go_back))