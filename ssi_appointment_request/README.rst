.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: https://www.gnu.org/licenses/agpl
   :alt: License: AGPL-3

===================
Appointment Request
===================

Description
-----------

**Appointment Request** extends the base Appointment module by providing a formal
request workflow. Users can submit appointment requests, select the appointment type
and desired date, and wait for an appointee to assign an available schedule slot.
The module integrates with the SSI approval and policy frameworks for multi-level
validation.

Key Features
------------

- Multi-step workflow: Draft → Confirm → Open → Done / Cancel / Reject
- Multi-level approval via ``ssi_multiple_approval_mixin``
- Policy-based access control per state via ``ssi_policy_mixin``
- Automatic sequence numbering for each request
- Link appointment request to available appointment schedules
- Configurable days-offset per appointment type for scheduling flexibility
- Online / Offline appointment method selection
- Auto-subscribe followers between request and schedule

Use Cases / Context
-------------------

- Organizations requiring formal request submission before an appointment is scheduled
- Scenarios where multiple approvers must validate a request before assigning a slot
- Teams needing audit trail and status tracking for all appointment requests

Installation
------------

To install this module, you need to:

1. Clone the branch ``15.0`` of the repository
   https://github.com/simetri-sinergi-id/ssi-appointment
2. Add the path to this repository in your configuration (``addons-path``)
3. Update the module list (must be in developer mode)
4. Go to menu *Apps → Apps → Main Apps*
5. Search for *Appointment Request*
6. Install the module

Installation & Usage
--------------------

1. Go to **Appointments → Requests**
2. Create a new request and fill in Contact, Type, and Date fields
3. Submit for approval; an approver assigns the schedule once approved
4. Once the schedule is linked and confirmed, the request moves to *Done*

FAQ
---

**Q: Can I cancel a request after approval?**
    Yes, cancellation is available from the Open state if permitted by policy settings.

**Q: What is the Days Offset?**
    It defines how many days after the requested date the appointment can earliest be
    scheduled. The default is configured on the Appointment Type.

**Q: Why can't I see available schedules?**
    Schedules are computed based on the request type, appointee, and date. Make sure
    there are *Ready* schedules that match the criteria.

Bug Tracker
-----------

Bugs are tracked on `GitHub Issues
<https://github.com/simetri-sinergi-id/ssi-appointment/issues>`_. In case of
trouble, please check there if your issue has already been reported. If you spotted
it first, help us smash it by providing detailed and welcomed feedback.

Credits
-------

Contributors
~~~~~~~~~~~~

* PT. Simetri Sinergi Indonesia

Maintainer
~~~~~~~~~~

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by PT. Simetri Sinergi Indonesia.
