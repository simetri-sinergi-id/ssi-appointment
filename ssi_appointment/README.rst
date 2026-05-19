.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: https://www.gnu.org/licenses/agpl-3.0.html
   :alt: License: AGPL-3

===========
Appointment
===========

Description
-----------

**Appointment** is a comprehensive scheduling module built on the
**@simetri-sinergi-id/ssi-appointment** technology suite for Odoo 15.
It provides a complete appointment scheduling workflow — from creating
appointment types and time slots through to confirming, opening, and
completing appointment sessions.

The module integrates with the SSI transaction mixin framework, delivering
a structured multi-state lifecycle (*Draft → Confirm → Ready → Open → Done*)
with built-in approval flow, portal access for clients, and flexible
appointee/co-appointee assignment.

Key Features
------------

- **Appointment Types:** Configurable categories for different kinds of appointments, with per-type allowed appointee restrictions.
- **Time Slot Management:** Define reusable time slots with start/end times and sequence ordering.
- **Multi-State Workflow:** Full lifecycle management — Draft, Confirm, Ready, Open, Done, Terminate, Cancel — powered by SSI transaction mixins.
- **Approval Integration:** Built-in approval flow for transitioning from Draft to Ready state.
- **Online & Offline Modes:** Track appointment method (online/offline), invitation links, and video call links.
- **Appointee & Co-Appointees:** Assign a primary appointee plus multiple co-appointees per schedule.
- **Portal Access:** Clients can view their appointment schedules via the Odoo customer portal.
- **Duplicate Prevention:** Constraint prevents double-booking the same appointee in the same time slot on the same date.
- **Open Source:** AGPL-3.0 license with community-driven improvements.

Use Cases / Context
-------------------

This module is suitable for any organization that needs to manage scheduled
appointments with structured workflows:

- **Consulting Firms:** Schedule client consultation sessions with specific consultants and time slots.
- **Healthcare Clinics:** Book patient appointments with doctors or specialists.
- **Training Centers:** Manage training session bookings between trainers and participants.
- **Service Providers:** Coordinate service appointments and track their progress from booking to completion.
- **Government Services:** Handle citizen appointment scheduling for public service counters.

The portal integration allows clients to track the status of their appointments
directly from the Odoo customer portal without requiring backend access.

Installation
------------

1. Clone the branch **15.0** of the repository: https://github.com/simetri-sinergi-id/ssi-appointment
2. Ensure the **ssi-mixin** repository is also available in your addons path (required dependency).
3. Add the path to this repository in your Odoo configuration (``addons-path``).
4. Update the module list (ensure you are in developer mode).
5. Go to menu *Apps → Apps → Main Apps*.
6. Search for *Appointment*.
7. Install the module.

Installation & Usage
--------------------

1. **Configure Appointment Types:** Go to *Appointment → Configuration → Types* and create the appointment categories your organization uses. Set allowed appointees per type.
2. **Define Time Slots:** Go to *Appointment → Configuration → Time Slots* and create the available time slots (e.g., 08:30–10:00, 10:00–11:30).
3. **Create Schedules:** Go to *Appointment → Schedules*, create a new appointment schedule, select the appointee, date, time slot, and type.
4. **Submit for Approval:** Confirm the schedule to trigger the approval workflow.
5. **Open & Complete:** Once approved (Ready), open the session and mark it as Done upon completion.

FAQ
---

- **Can the same appointee be booked twice in the same slot?** No — a validation constraint prevents double-booking the same appointee in the same time slot on the same date.
- **Can clients see their appointments without backend access?** Yes — the portal controller exposes appointment schedules on the Odoo customer portal (``/my/appointment-schedules``).
- **What Odoo version is supported?** Odoo 15.0.
- **Is the approval flow required?** The approval flow (Confirm → Ready) is built in via ``ssi_transaction_confirm_mixin``. It can be bypassed by configuring the policy template.
- **Contribute?** Fork, branch, and submit a pull request on `GitHub <https://github.com/simetri-sinergi-id/ssi-appointment>`_.

Bug Tracker
-----------

Bugs are tracked on `GitHub Issues <https://github.com/simetri-sinergi-id/ssi-appointment/issues>`_.
In case of trouble, please check there if your issue has already been reported.
If you spotted it first, help us smash it by providing detailed and welcomed feedback.

Credits
-------

**Contributors:**

- **Core Development:**

  - Andhitia Rama <andhitia.r@gmail.com>

- **Community:** Thanks to all community members who reported issues and provided feedback.
- **Special Thanks:** To the Odoo Community Association (OCA) for the development guidelines and best practices.

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by `PT. Simetri Sinergi Indonesia <https://simetri-sinergi.id>`_.
