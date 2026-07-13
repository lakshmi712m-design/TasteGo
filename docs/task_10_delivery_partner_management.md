# Task 10 — Delivery Partner Management

## Objective

The objective of this task is to allow the **admin to manage delivery partners on the platform**. Delivery partners are responsible for delivering food orders from restaurants to customers.

In this task, the admin will be able to:

- Add delivery partners
- Assign delivery areas
- Activate or deactivate delivery partners
- View the delivery partner listing page

Additionally, when creating a delivery partner, the system must also create a **login user account** for that delivery partner.

---

## Understanding Delivery Partner Management

Delivery partners play an important role in the food delivery workflow. Once a customer places an order and the restaurant prepares it, a delivery partner is responsible for delivering the order to the customer.

Managing delivery partners allows the admin to:

- Register new delivery partners
- Assign delivery areas
- Monitor delivery partner availability
- Temporarily disable delivery partners when needed

This ensures that the system always has **active delivery partners available for deliveries**.

---

## Delivery Partner Listing Page

The delivery partner listing page allows the admin to view **all delivery partners registered in the system**.

This page should display basic information about each delivery partner such as:

- Delivery partner name
- Email
- Assigned delivery area
- Status (Active or Inactive)

The listing page acts as the **central management view** where the admin can:

- See all delivery partners
- Add a new delivery partner
- Edit delivery partner details
- Activate or deactivate delivery partners

---

## Adding a Delivery Partner

The admin should be able to add a new delivery partner to the system.

When creating a delivery partner, the admin must provide the following details:

- Delivery partner name
- Email ID
- Password
- Confirm password
- Delivery area

The **Email ID and password** are required because a delivery partner must have a **user account to log into the system**.

When the form is submitted, the system should:

1. Validate the required fields.
2. Ensure that the email is unique.
3. Hash the password before storing it.
4. Create a user account with the role **delivery_partner**.
5. Store delivery partner details in the delivery partner table.
6. Set the delivery partner status to **Active by default**.

---

## Editing Delivery Partner Details

The admin should also be able to update delivery partner information.

While editing delivery partner details, the admin should be able to update:

- Delivery partner name
- Delivery area
- Status (Active or Inactive)

However, the following fields **should not appear in the edit form**:

- Email ID
- Password
- Confirm password

These fields are only required when **creating a delivery partner account**, not when editing their profile information.

---

## Assigning Delivery Areas

Each delivery partner should be associated with a **delivery area**.

The delivery area represents the geographic region where the delivery partner operates.

Assigning delivery areas helps the system ensure that delivery partners are assigned orders **within their service region**.

For this task, delivery areas can be implemented as **simple text values** representing a city, locality, or zone.

---

## Activating and Deactivating Delivery Partners

There may be situations where a delivery partner should not receive orders temporarily. For example:

- The delivery partner is unavailable
- The delivery partner is inactive
- The delivery partner is under review

Instead of deleting delivery partners, the admin should be able to **activate or deactivate them**.

If a delivery partner is marked as **inactive**:

- They should not receive delivery assignments.
- Their information should still remain in the system.

This approach helps maintain **historical records and system consistency**.

---

## Access Control

Delivery partner management operations must only be accessible to **admin users**.

Other roles such as:

- Restaurant staff
- Delivery partners
- Customers

should not be able to add, edit, or deactivate delivery partners.

All delivery partner management routes must verify that the logged-in user has the **admin role** before allowing access.

---

## Template Organization

Delivery partner management templates should be placed inside the **admin templates directory**.

Typical templates include:

- Delivery partner listing page
- Add delivery partner form
- Edit delivery partner form

All templates should extend the **base layout template** so the application maintains a consistent interface.

---

## Validation Rules

Basic validation must be applied when creating a delivery partner.

Examples include:

- Name must not be empty
- Email must not be empty
- Password must not be empty
- Password and confirm password must match
- Delivery area must be provided

Clear error messages should be shown if validation fails.

---

## Expected Outcome

After completing this task:

- Admins will be able to **view all delivery partners**.
- Admins will be able to **add delivery partners**.
- A **user account will be created for each delivery partner**.
- Admins will be able to **assign delivery areas**.
- Admins will be able to **edit delivery partner details**.
- Admins will be able to **activate or deactivate delivery partners**.
- Delivery partner management will be restricted to **admin users only**.

This feature ensures that the platform can **manage and control delivery resources effectively**.

---

## Next Task

The next task focuses on **Restaurant Staff Features**.

Restaurant staff will be able to:

- Access their restaurant dashboard
- View restaurant details
- View menu items
- View incoming orders
