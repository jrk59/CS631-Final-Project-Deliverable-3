# CS631-Final-Project-Deliverable-3

## Setup

1. Install Python 3, then run: `py -m pip install mysql-connector-python`
2. Run `01_schema.sql` and `02_sample_data.sql` in MySQL.
3. Put your MySQL username and password in `config.py`.

## Running

Run `py app.py`. The main menu shows "Connected to database" if the login worked.

## Using the app

The main menu has four buttons. Each one opens a submenu, and every submenu has a **Back** button.

### General

- Results open in a pop-up table.
- When the app needs information, a form opens. Fill it in and click **Submit** or click **Cancel**.
- In a search, fill in only the boxes you care about. Blank boxes are ignored, and leaving everything blank shows all rows. Names and emails match partial text.
- To edit from a table, click a row, then click **Update selected** or **Delete selected**. Update opens a form already filled in with that row's values. The table refreshes afterward.
- Deleting a customer also deletes their hubs, devices and rules. Deleting a device also deletes its events and readings.
- Constraint violations, like a duplicate ID or a blank required box, show an error message and nothing is saved.

### Device and Event Management

- View, search, add, update and remove devices.
- **Show device status** lists every device's status, category and hub.
- **Show events for a device** shows a device's events, newest first. Leave the ID blank to see all events.

### Rule and Automation Management

- View, search, add, update and remove rules.
- **Show rules for a customer** lists a customer's rules..
- **Manage triggers** and **Manage actions** let you add, update and remove triggers and actions, and link or unlink them to rules. Unlinking only removes the connection, not the trigger, action or rule.

To set up a new automation: add the rule, add its triggers and actions, then link each one to the rule.

### Customer and Subscription Management

- View, search, add, update and remove customers.
- **Show customer status** lists each customer's hubs, monthly cost and status. A customer is Active if at least one of their hubs is on a plan.
- **Manage subscriptions** lets you view plans and subscriptions, add a hub for a customer, change a hub's plan, or cancel a hub's plan.

### Reporting

- **Events per device category per month:** how many events each category had each month.
- **Average readings per device:** total readings divided by the number of devices.
- **Top 10 devices by events:** the devices with the most events.
- **Customers with highest monthly cost:** the top 10 customers by total plan cost.
- **Automation rules per customer:** how many rules each customer has.
