-- ============================================================
-- SmartHomeHub — CS 631 Project Deliverable 3
-- Part 1: Database schema (CREATE TABLE statements)
-- Yezen Armout, Joseph Kane
-- ============================================================

DROP DATABASE IF EXISTS smarthomehub;
CREATE DATABASE smarthomehub;
USE smarthomehub;

-- ------------------------------------------------------------
-- CUSTOMER
-- ------------------------------------------------------------
CREATE TABLE CUSTOMER (
    CID      INT PRIMARY KEY,
    NAME     VARCHAR(100) NOT NULL,
    ADDRESS  VARCHAR(200),
    EMAIL    VARCHAR(100) NOT NULL UNIQUE          -- secondary key
);

-- ------------------------------------------------------------
-- PLAN
-- ------------------------------------------------------------
CREATE TABLE PLAN (
    PID    INT PRIMARY KEY,
    PNAME  VARCHAR(50)  NOT NULL UNIQUE,           -- secondary key
    COST   DECIMAL(6,2) NOT NULL,                  -- monthly cost
    CHECK (COST >= 0)
);

-- ------------------------------------------------------------
-- HUB
-- ------------------------------------------------------------
CREATE TABLE HUB (
    HID       INT PRIMARY KEY,
    LOCATION  VARCHAR(100) NOT NULL,
    DATE      DATE         NOT NULL,               -- install date
    PID       INT NULL,
    CID       INT NOT NULL,
    FOREIGN KEY (PID) REFERENCES PLAN(PID)
        ON DELETE RESTRICT,                        -- can't delete a plan hubs still use
    FOREIGN KEY (CID) REFERENCES CUSTOMER(CID)
        ON DELETE CASCADE                          -- removing a customer removes their hubs
);

-- ------------------------------------------------------------
-- RULE
-- ------------------------------------------------------------
CREATE TABLE RULE (
    RID    INT PRIMARY KEY,
    RNAME  VARCHAR(100) NOT NULL,
    HID    INT NOT NULL,
    FOREIGN KEY (HID) REFERENCES HUB(HID)
        ON DELETE CASCADE                          -- removing a hub removes its rules
);

-- ------------------------------------------------------------
-- DEVICE — superclass
-- ------------------------------------------------------------
CREATE TABLE DEVICE (
    DID       INT PRIMARY KEY,
    STATUS    VARCHAR(10) NOT NULL DEFAULT 'Online',
    CATEGORY  VARCHAR(20) NOT NULL,                -- Lighting, Security, Climate, Energy, ...
    DEVNAME   VARCHAR(50) NOT NULL,
    HID       INT NOT NULL,
    CHECK (STATUS IN ('Online', 'Offline')),
    FOREIGN KEY (HID) REFERENCES HUB(HID)
        ON DELETE CASCADE                          -- removing a hub removes its devices
);

-- ------------------------------------------------------------
-- ACTION
-- ------------------------------------------------------------
CREATE TABLE ACTION (
    AID         INT PRIMARY KEY,
    ACTIONTYPE  VARCHAR(100) NOT NULL,             -- e.g. 'Turn on', 'Lock'
    DID         INT NOT NULL,
    FOREIGN KEY (DID) REFERENCES DEVICE(DID)
        ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- TRIGGER
-- ------------------------------------------------------------
CREATE TABLE `TRIGGER` (
    TID          INT PRIMARY KEY,
    `CONDITION`  VARCHAR(200) NOT NULL,            -- e.g. 'Motion detected'
    DID          INT NOT NULL,                     -- the device the trigger watches
    FOREIGN KEY (DID) REFERENCES DEVICE(DID)
        ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- EXECUTES
-- ------------------------------------------------------------
CREATE TABLE EXECUTES (
    AID  INT,
    RID  INT,
    PRIMARY KEY (AID, RID),
    FOREIGN KEY (AID) REFERENCES ACTION(AID) ON DELETE CASCADE,
    FOREIGN KEY (RID) REFERENCES RULE(RID)   ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- IS_ACTIVATED_BY
-- ------------------------------------------------------------
CREATE TABLE IS_ACTIVATED_BY (
    TID  INT,
    RID  INT,
    PRIMARY KEY (TID, RID),
    FOREIGN KEY (TID) REFERENCES `TRIGGER`(TID) ON DELETE CASCADE,
    FOREIGN KEY (RID) REFERENCES RULE(RID)      ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- READING — weak entity, owner DEVICE
-- ------------------------------------------------------------
CREATE TABLE READING (
    READID      INT,
    DID         INT,
    READSTATUS  VARCHAR(30)   NOT NULL,            -- reading type: Temperature, Humidity, Motion, ...
    VALUE       DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (READID, DID),
    FOREIGN KEY (DID) REFERENCES DEVICE(DID) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- EVENT — weak entity, owner DEVICE
-- ------------------------------------------------------------
CREATE TABLE EVENT (
    EID          INT,
    DID          INT,
    TIMESTAMP    DATETIME     NOT NULL,
    DESCRIPTION  VARCHAR(200) NOT NULL,
    PRIMARY KEY (EID, DID),
    FOREIGN KEY (DID) REFERENCES DEVICE(DID) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Device subclasses
-- ------------------------------------------------------------
CREATE TABLE S_CAMERA (
    SCID        INT PRIMARY KEY,                   -- = DEVICE.DID
    RESOLUTION  VARCHAR(20) NOT NULL,              -- e.g. '1080p', '4K'
    VIEWFIELD   INT         NOT NULL,              -- field of view, degrees
    CHECK (VIEWFIELD BETWEEN 1 AND 360),
    FOREIGN KEY (SCID) REFERENCES DEVICE(DID) ON DELETE CASCADE
);

CREATE TABLE S_LOCK (
    SLID          INT PRIMARY KEY,                 -- = DEVICE.DID
    LOCKTYPE      VARCHAR(30) NOT NULL,            -- e.g. 'Deadbolt', 'Keypad'
    BATTERYLEVEL  INT         NOT NULL,            -- percent
    CHECK (BATTERYLEVEL BETWEEN 0 AND 100),
    FOREIGN KEY (SLID) REFERENCES DEVICE(DID) ON DELETE CASCADE
);

CREATE TABLE THERMOSTAT (
    THID     INT PRIMARY KEY,                      -- = DEVICE.DID
    MINTEMP  DECIMAL(4,1) NOT NULL,                -- degrees F
    MAXTEMP  DECIMAL(4,1) NOT NULL,
    CHECK (MINTEMP < MAXTEMP),
    FOREIGN KEY (THID) REFERENCES DEVICE(DID) ON DELETE CASCADE
);
