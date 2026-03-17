# System Overview

This project extends Open WebUI by adding a custom **License Enforcement System** combined with **Audit Logging and Admin Monitoring** features.

The goal is to simulate how real SaaS systems control user access and track system activity.

---

## Implemented Features

* License enforcement
* User limit control
* Audit logging system
* Admin monitoring pages

---

## License Enforcement

The system enforces a maximum number of users based on a local license configuration file.

Before creating a new user (via signup or admin panel), the system checks:

* Current number of users
* Maximum allowed users from the license

If the limit is reached, the system blocks the operation and returns an error.

---

## Audit Logging

All important system events are recorded in the database.

Examples of logged events:

* `USER_SIGNUP`
* `LICENSE_LIMIT_REACHED`

Each log contains:

* User name
* Email
* Event type
* Details
* Timestamp

---

## Admin Monitoring

Two new admin pages were added to monitor the system:

### Audit Logs

Displays all system activity including:

* User registrations
* License violations

### License Status

Displays license information such as:

* License name
* Maximum users
* Current users
* License status (Active / Limit Reached)
