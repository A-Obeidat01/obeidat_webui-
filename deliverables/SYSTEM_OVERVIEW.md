# System Overview

This project extends Open WebUI by introducing a custom **License Enforcement System** combined with **Audit Logging** and **Admin Monitoring** features.

The goal is to simulate real-world SaaS behavior where access is controlled and system activity is tracked for accountability and security.

---

## Implemented Features

- License enforcement
- User limit control
- Audit logging system
- Admin monitoring pages

---

## License Enforcement

The system enforces a maximum number of users based on a local license configuration file (`license.json`).

Before allowing user creation (via signup or admin panel), the backend validates:

- Current number of users in the system
- Maximum allowed users defined in the license

If the limit is reached:

- The operation is blocked
- A clear error message is returned to the user

---

## Audit Logging

All critical system events are recorded in the database for monitoring and traceability.

### Logged Events

- `USER_SIGNUP`
- `LICENSE_LIMIT_REACHED`

### Each log entry includes:

- User ID (if available)
- User name
- Email
- Event type
- Event details
- Timestamp

This allows administrators to track system usage and detect policy violations.

---

## Admin Monitoring

Two dedicated admin pages were added to provide visibility into system activity and license status.

### Audit Logs Page

Displays system activity such as:

- User registrations
- Blocked signup attempts due to license limits

### License Status Page

Displays license information including:

- License name
- Maximum allowed users
- Current number of users
- License status (Active / Limit Reached)

---

## Summary

This extension demonstrates how backend validation, logging, and admin interfaces can be combined to implement a simple but effective licensing system similar to production SaaS platforms.