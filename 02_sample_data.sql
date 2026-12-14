-- ============================================================
-- SmartHomeHub — CS 631 Project Deliverable 3
-- Part 2: Sample data (INSERT statements)
-- Yezen Armout, Joseph Kane
-- ============================================================

USE smarthomehub;

-- ------------------------------------------------------------
-- CUSTOMER
-- ------------------------------------------------------------
INSERT INTO CUSTOMER (CID, NAME, ADDRESS, EMAIL) VALUES
    (1, 'Maria Lopez', '12 Oak St, Newark, NJ', 'maria.lopez@email.com'),
    (2, 'James Carter', '45 Maple Ave, Clifton, NJ', 'james.carter@email.com'),
    (3, 'Aisha Khan', '8 Pine Rd, Hoboken, NJ', 'aisha.khan@email.com'),
    (4, 'Daniel Kim', '230 Elm St, Montclair, NJ', 'daniel.kim@email.com'),
    (5, 'Sofia Rossi', '17 Birch Ln, Jersey City, NJ', 'sofia.rossi@email.com'),
    (6, 'Ethan Brooks', '99 Cedar Ct, Paterson, NJ', 'ethan.brooks@email.com');

-- ------------------------------------------------------------
-- PLAN
-- Monthly service plans.
-- ------------------------------------------------------------
INSERT INTO PLAN (PID, PNAME, COST) VALUES
    (1, 'Basic', 9.99),
    (2, 'Premium', 19.99),
    (3, 'SecurityPlus', 29.99);

-- ------------------------------------------------------------
-- HUB
-- ------------------------------------------------------------
INSERT INTO HUB (HID, LOCATION, DATE, PID, CID) VALUES
    (1, 'Main House - Living Room', '2026-01-15', 2, 1),
    (2, 'Main House - Garage', '2026-03-02', 3, 1),
    (3, 'Home - Main Floor', '2026-02-10', 1, 2),
    (4, 'Apartment - Entry', '2026-04-20', 3, 3),
    (5, 'Apartment - Upstairs', '2026-05-05', 1, 3),
    (6, 'Main House', '2026-06-12', 2, 4),
    (7, 'Beach House', '2026-07-01', NULL, 4),
    (8, 'Condo', '2026-08-18', 1, 5);

-- ------------------------------------------------------------
-- DEVICE
-- ------------------------------------------------------------
INSERT INTO DEVICE (DID, STATUS, CATEGORY, DEVNAME, HID) VALUES
    (1, 'Online', 'Security', 'Front Door Lock', 1),
    (2, 'Online', 'Security', 'Porch Camera', 1),
    (3, 'Online', 'Lighting', 'Living Room Lights', 1),
    (4, 'Online', 'Climate', 'Hallway Thermostat', 1),
    (5, 'Offline', 'Security', 'Garage Camera', 2),
    (6, 'Online', 'Security', 'Garage Door Lock', 2),
    (7, 'Online', 'Lighting', 'Kitchen Lights', 3),
    (8, 'Offline', 'Energy', 'Smart Plug', 3),
    (9, 'Online', 'Climate', 'Main Thermostat', 3),
    (10, 'Online', 'Security', 'Entry Lock', 4),
    (11, 'Online', 'Security', 'Hall Camera', 4),
    (12, 'Online', 'Security', 'Motion Sensor', 5),
    (13, 'Online', 'Lighting', 'Bedroom Lights', 5),
    (14, 'Online', 'Energy', 'Energy Monitor', 6),
    (15, 'Offline', 'Lighting', 'Patio Lights', 6),
    (16, 'Online', 'Security', 'Back Door Lock', 8),
    (17, 'Online', 'Climate', 'Condo Thermostat', 8);

-- ------------------------------------------------------------
-- Device subclasses
-- ------------------------------------------------------------
INSERT INTO S_LOCK (SLID, LOCKTYPE, BATTERYLEVEL) VALUES
    (1, 'Deadbolt', 85),
    (6, 'Keypad', 40),
    (10, 'Smart Deadbolt', 92),
    (16, 'Keypad', 15);
INSERT INTO S_CAMERA (SCID, RESOLUTION, VIEWFIELD) VALUES
    (2, '1080p', 130),
    (5, '4K', 110),
    (11, '2K', 120);
INSERT INTO THERMOSTAT (THID, MINTEMP, MAXTEMP) VALUES
    (4, 60.0, 85.0),
    (9, 58.0, 82.0),
    (17, 62.0, 80.0);

-- ------------------------------------------------------------
-- READING
-- ------------------------------------------------------------
INSERT INTO READING (READID, DID, READSTATUS, VALUE) VALUES
    (1, 1, 'Battery (%)', 90),
    (2, 1, 'Battery (%)', 87),
    (3, 1, 'Battery (%)', 85),
    (1, 2, 'Motion', 1),
    (2, 2, 'Motion', 0),
    (3, 2, 'Motion', 1),
    (1, 4, 'Temperature', 71.5),
    (2, 4, 'Temperature', 70.0),
    (3, 4, 'Temperature', 68.5),
    (4, 4, 'Temperature', 67.0),
    (5, 4, 'Temperature', 69.5),
    (6, 4, 'Temperature', 72.0),
    (1, 6, 'Battery (%)', 45),
    (2, 6, 'Battery (%)', 40),
    (1, 9, 'Temperature', 68.0),
    (2, 9, 'Temperature', 66.5),
    (3, 9, 'Temperature', 65.0),
    (4, 9, 'Temperature', 67.5),
    (5, 9, 'Temperature', 70.0),
    (1, 10, 'Battery (%)', 95),
    (2, 10, 'Battery (%)', 92),
    (1, 11, 'Motion', 0),
    (2, 11, 'Motion', 1),
    (1, 12, 'Motion', 1),
    (2, 12, 'Motion', 0),
    (3, 12, 'Motion', 1),
    (4, 12, 'Motion', 1),
    (5, 12, 'Motion', 0),
    (6, 12, 'Motion', 1),
    (1, 14, 'Power (kWh)', 3.2),
    (2, 14, 'Power (kWh)', 4.75),
    (3, 14, 'Power (kWh)', 5.4),
    (4, 14, 'Power (kWh)', 2.9),
    (5, 14, 'Power (kWh)', 6.1),
    (1, 16, 'Battery (%)', 20),
    (2, 16, 'Battery (%)', 15),
    (1, 17, 'Temperature', 72.5),
    (2, 17, 'Temperature', 71.0),
    (3, 17, 'Temperature', 70.5),
    (4, 17, 'Temperature', 73.0);

-- ------------------------------------------------------------
-- EVENT
-- ------------------------------------------------------------
INSERT INTO EVENT (EID, DID, TIMESTAMP, DESCRIPTION) VALUES
    (12, 42, '2026-12-01 14:24:00', 'Demo Event'),
    (1, 1, '2026-12-01 14:24:00', 'Door locked'),
    (2, 1, '2026-10-18 19:37:00', 'Door unlocked'),
    (3, 1, '2026-11-23 07:50:00', 'Door locked'),
    (4, 1, '2026-12-04 12:03:00', 'Door unlocked'),
    (5, 1, '2026-10-02 17:16:00', 'Door locked'),
    (6, 1, '2026-11-08 22:29:00', 'Door unlocked'),
    (7, 1, '2026-12-07 10:42:00', 'Door locked'),
    (1, 2, '2026-10-20 17:35:00', 'Motion detected'),
    (2, 2, '2026-11-25 22:48:00', 'Recording started'),
    (3, 2, '2026-12-06 10:01:00', 'Recording stopped'),
    (4, 2, '2026-10-04 15:14:00', 'Motion detected'),
    (5, 2, '2026-11-10 20:27:00', 'Recording started'),
    (1, 3, '2026-11-27 20:46:00', 'Lights turned on'),
    (2, 3, '2026-12-08 08:59:00', 'Lights turned off'),
    (3, 3, '2026-10-06 13:12:00', 'Lights turned on'),
    (4, 3, '2026-11-12 18:25:00', 'Lights turned off'),
    (1, 4, '2026-12-10 06:57:00', 'Temperature set to 68°F'),
    (2, 4, '2026-10-08 11:10:00', 'Heating turned on'),
    (1, 5, '2026-10-10 09:08:00', 'Motion detected'),
    (1, 6, '2026-11-18 12:19:00', 'Door locked'),
    (2, 6, '2026-12-05 17:32:00', 'Door unlocked'),
    (3, 6, '2026-10-27 22:45:00', 'Door locked'),
    (4, 6, '2026-11-03 10:58:00', 'Door unlocked'),
    (1, 7, '2026-12-07 15:30:00', 'Lights turned on'),
    (2, 7, '2026-10-29 20:43:00', 'Lights turned off'),
    (3, 7, '2026-11-05 08:56:00', 'Lights turned on'),
    (1, 8, '2026-10-31 18:41:00', 'High power usage detected'),
    (1, 9, '2026-11-09 21:52:00', 'Temperature set to 68°F'),
    (2, 9, '2026-12-02 09:05:00', 'Heating turned on'),
    (1, 10, '2026-12-04 07:03:00', 'Door locked'),
    (2, 10, '2026-10-19 12:16:00', 'Door unlocked'),
    (3, 10, '2026-11-26 17:29:00', 'Door locked'),
    (4, 10, '2026-12-07 22:42:00', 'Door unlocked'),
    (5, 10, '2026-10-03 10:55:00', 'Door locked'),
    (6, 10, '2026-11-11 15:08:00', 'Door unlocked'),
    (1, 11, '2026-10-21 10:14:00', 'Motion detected'),
    (2, 11, '2026-11-28 15:27:00', 'Recording started'),
    (3, 11, '2026-12-09 20:40:00', 'Recording stopped'),
    (1, 12, '2026-11-30 13:25:00', 'Motion detected'),
    (2, 12, '2026-12-11 18:38:00', 'Motion detected'),
    (3, 12, '2026-10-07 06:51:00', 'Motion detected'),
    (4, 12, '2026-11-15 11:04:00', 'Motion detected'),
    (5, 12, '2026-12-02 16:17:00', 'Motion detected'),
    (1, 13, '2026-12-01 16:36:00', 'Lights turned on'),
    (2, 13, '2026-10-09 21:49:00', 'Lights turned off'),
    (1, 14, '2026-10-11 19:47:00', 'High power usage detected'),
    (2, 14, '2026-11-19 07:00:00', 'Device powered off'),
    (3, 14, '2026-12-06 12:13:00', 'High power usage detected'),
    (1, 15, '2026-11-21 22:58:00', 'Lights turned on'),
    (1, 16, '2026-12-10 08:09:00', 'Door locked'),
    (2, 16, '2026-10-30 13:22:00', 'Door unlocked'),
    (3, 16, '2026-11-08 18:35:00', 'Door locked'),
    (1, 17, '2026-10-01 11:20:00', 'Temperature set to 68°F');

-- ------------------------------------------------------------
-- RULE
-- ------------------------------------------------------------
INSERT INTO RULE (RID, RNAME, HID) VALUES
    (1, 'Good Night', 1),
    (2, 'Leaving Home', 1),
    (3, 'Garage Security', 2),
    (4, 'Morning Warmup', 3),
    (5, 'Welcome Home', 4),
    (6, 'Motion Lights', 5),
    (7, 'Energy Saver', 6);

-- ------------------------------------------------------------
-- TRIGGER
-- ------------------------------------------------------------
INSERT INTO `TRIGGER` (TID, `CONDITION`, DID) VALUES
    (1, 'Front door locked after 10 PM', 1),
    (2, 'Front door locked from outside', 1),
    (3, 'Motion detected in garage', 5),
    (4, 'Temperature below 65°F', 9),
    (5, 'Entry door unlocked', 10),
    (6, 'Motion detected', 12),
    (7, 'Power usage above 5 kWh', 14),
    (8, 'Porch motion after dark', 2);

-- ------------------------------------------------------------
-- ACTION
-- ------------------------------------------------------------
INSERT INTO ACTION (AID, ACTIONTYPE, DID) VALUES
    (1, 'Turn off', 3),
    (2, 'Set to 66°F', 4),
    (3, 'Lock', 6),
    (4, 'Start recording', 5),
    (5, 'Set to 70°F', 9),
    (6, 'Stop recording', 11),
    (7, 'Lock after 5 min', 10),
    (8, 'Turn on', 13),
    (9, 'Turn off', 15);

-- ------------------------------------------------------------
-- IS_ACTIVATED_BY
-- ------------------------------------------------------------
INSERT INTO IS_ACTIVATED_BY (TID, RID) VALUES
    (1, 1),
    (8, 1),
    (2, 2),
    (3, 3),
    (4, 4),
    (5, 5),
    (6, 6),
    (7, 7);

-- ------------------------------------------------------------
-- EXECUTES
-- ------------------------------------------------------------
INSERT INTO EXECUTES (AID, RID) VALUES
    (1, 1),
    (2, 1),
    (1, 2),
    (2, 2),
    (3, 3),
    (4, 3),
    (5, 4),
    (6, 5),
    (7, 5),
    (8, 6),
    (9, 7);
