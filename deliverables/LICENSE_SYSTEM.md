# License Enforcement System – Open WebUI Extension

This feature adds a simple licensing system to Open WebUI.

The goal is to simulate how SaaS platforms enforce license limits and track system activity.

---

# Implemented Features

## 1. License User Limit

A license configuration defines the maximum number of users allowed.

Example:

max_users = 5

When the limit is reached, the system blocks new user registrations.

---

## 2. Signup Validation

During signup the backend checks:

current_users >= max_users

If the limit is exceeded, the request is rejected.

---

## 3. Audit Logging

System events are recorded in the database.

Logged events include:

USER_SIGNUP  
LICENSE_LIMIT_REACHED

Each log stores:

- user name
- email
- event type
- details
- timestamp

---

## 4. Admin Monitoring UI

Two new admin pages were added.

### Audit Logs

Displays system activity such as:

- user registrations
- license violations

### License Status

Displays license information including:

- license name
- maximum users
- current users
- license status