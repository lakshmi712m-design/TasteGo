# Task 8 — Admin Dashboard

## Objective

The objective of this task is to create the **Admin Dashboard**, which acts as the main control panel for platform administrators.

The admin dashboard allows administrators to **monitor and manage core platform entities**, including users, restaurants, and delivery partners.

This page serves as the **central entry point for all administrative operations** in the system.

---

## Understanding the Admin Role

Admins are responsible for **managing the platform** and ensuring that all other users and services function correctly.

Unlike other roles, the admin does not participate directly in food ordering or delivery. Instead, the admin oversees the system and manages important resources such as:

- Users
- Restaurants
- Delivery partners

The admin dashboard provides a **high-level overview** and quick access to these management features.

---

## Admin Dashboard Page

The admin dashboard acts as the **home page for admin users** after login.

This page should display basic administrative options and navigation links to important sections of the system.

Typical elements on the admin dashboard include:

- Welcome message for the admin user
- Navigation links to management sections
- Quick access to user-related information
- Access to restaurant management
- Access to delivery partner management

The dashboard should remain **simple and clear**, since this project focuses primarily on backend functionality rather than complex UI design.

---

## Viewing All Users

Admins should be able to view a **list of all users registered in the system**.

This list helps the admin monitor platform usage and identify different types of users.

The user listing should display basic information such as:

- User name
- Email
- Role
- Account creation date

This feature provides visibility into **who is using the platform** and what role they belong to.

---

## Viewing Restaurants

Admins must be able to view a **list of restaurants registered on the platform**.

This allows administrators to verify that restaurants are properly registered and active.

The restaurant listing should display basic restaurant details such as:

- Restaurant name
- Address or location
- Status (active or inactive)

Later tasks will allow admins to **add, edit, and manage restaurants**, but in this task the focus is on viewing the list.

---

## Viewing Delivery Partners

Admins should also be able to view a **list of delivery partners** available on the platform.

Delivery partners are responsible for delivering food orders from restaurants to customers.

The delivery partner list should display information such as:

- Delivery partner name
- Contact information
- Assigned delivery area
- Status (active or inactive)

This view allows the admin to monitor **delivery resources available in the system**.

---

## Access Control

The admin dashboard and related pages must only be accessible to **admin users**.

If a non-admin user attempts to access these pages, the system should block the request and redirect them to an appropriate page.

This ensures that administrative operations remain **restricted to authorized users**.

---

## Template Structure

Admin-related pages should be organized under the **admin templates directory**.

This helps maintain a clean project structure and separates admin interfaces from other parts of the application.

Example structure may include:

- Admin dashboard page
- Users listing page
- Restaurants listing page
- Delivery partners listing page

All templates should extend the **base layout template** created earlier so that they maintain a consistent design with the rest of the application.

---

## Expected Outcome

After completing this task:

- Admin users will have access to a **dedicated dashboard page**.
- The admin dashboard will act as the **central hub for administrative operations**.
- Admins will be able to view:
  - All users
  - Restaurants
  - Delivery partners
- Access to these pages will be **restricted to admin users only**.

This task establishes the **foundation for admin management features**, which will be expanded in upcoming tasks.

---

## Next Task

The next task focuses on **Restaurant Management**.

Admins will be able to:

- Add restaurants
- Edit restaurant details
- Activate or deactivate restaurants
- Manage the restaurant listing page
