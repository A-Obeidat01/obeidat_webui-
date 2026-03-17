# License Enforcement System – Open WebUI Extension

This feature introduces a simple licensing system into Open WebUI.

The goal is to simulate how real SaaS platforms enforce user limits and monitor system activity.

---

## Implemented Features

### 1. License User Limit

A license configuration file (`license.json`) defines the maximum number of allowed users.

### License Configuration

The license file is located at:

backend/open_webui/license/license.json

Example:

{
  "enabled": true,
  "max_users": 5,
  "license_name": "Cyporg Academy Demo License"
}

Fields:

- enabled: Enables or disables license enforcement
- max_users: Maximum number of users allowed
- license_name: Display name in the admin panel

---

When the limit is reached, the system prevents any additional user registrations.

---

### 2. Signup Validation

During user signup, the backend validates:

current_users >= max_users

If the limit is exceeded:

- The request is rejected
- The user is not created
- A clear error message is returned

---

### 3. Audit Logging

All important system events are recorded in the database for tracking and analysis.

#### Logged Events

- USER_SIGNUP
- LICENSE_LIMIT_REACHED

#### Each log entry includes:

- User ID (if available)
- User name
- Email
- Event type
- Event details
- Timestamp

This ensures traceability and visibility of system behavior.

---

### 4. Admin Monitoring UI

Two new admin pages provide visibility into system activity and license status.

#### Audit Logs

Displays system activity such as:

- User registrations
- Blocked signup attempts due to license limits

#### License Status

Displays license information including:

- License name
- Maximum allowed users
- Current number of users
- License status (Active / Limit Reached)

---

## Summary

This feature demonstrates how license validation, audit logging, and admin monitoring can be combined to build a simple but effective access control system similar to those used in production SaaS platforms.