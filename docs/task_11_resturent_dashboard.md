
# Task 11 — Restaurant Dashboard

## Objective

The objective of this task is to create a **dashboard for restaurant staff** so they can manage their restaurant operations within the platform.

Restaurant staff should be able to:

- Access a dedicated restaurant dashboard
- View their restaurant details
- View menu items available in their restaurant
- View incoming customer orders

This dashboard acts as the **central workspace for restaurant staff** where they can monitor restaurant activity and manage food orders.

---

## Understanding the Restaurant Dashboard

In a food delivery platform, restaurants are responsible for preparing food after receiving customer orders. Restaurant staff must have a simple interface where they can quickly see:

- Restaurant information
- Menu items offered by the restaurant
- New incoming orders from customers

The restaurant dashboard should be designed to help staff **monitor operations efficiently without unnecessary complexity**.

---

## Restaurant Home Page

The restaurant home page serves as the **main landing page for restaurant staff after login**.

This page should display key information related to the restaurant, such as:

- Restaurant name
- Restaurant address
- Restaurant status
- Quick links to menu management and order viewing

The purpose of this page is to provide **a quick overview of the restaurant and its activity**.

---

## Viewing Restaurant Details

Restaurant staff should be able to view the details of the restaurant they are associated with.

The restaurant details page should display information such as:

- Restaurant name
- Address
- Location
- Status (active or inactive)

These details are generally managed by the **admin**, so restaurant staff will only be able to **view the information**, not modify it.

This ensures that **restaurant identity and configuration remain controlled by the admin**.

---

## Viewing Menu Items

Restaurant staff should be able to view the menu items that belong to their restaurant.

The menu listing page should display:

- Item name
- Price
- Availability status

This allows restaurant staff to confirm what items are currently available for customers to order.

Full menu management (creating, updating, or deleting menu items) will be handled in the **next task**.

---

## Viewing Incoming Orders

One of the most important responsibilities of restaurant staff is **handling customer orders**.

The dashboard should allow restaurant staff to view **incoming orders placed by customers**.

The orders page should display basic information such as:

- Order ID
- Customer name
- Ordered items
- Order status
- Order time

This enables restaurant staff to **quickly identify new orders and start preparing them**.

At this stage, restaurant staff will only **view incoming orders**. More advanced order management actions will be handled in later tasks.

---

## Access Control

The restaurant dashboard must only be accessible to users with the role **restaurant_staff**.

Other roles should not be able to access these pages.

For example:

- Admin users should not access restaurant staff dashboards
- Delivery partners should not access restaurant management pages
- Customers should not access restaurant staff tools

All restaurant dashboard routes must verify that the logged-in user has the **restaurant_staff role** before granting access.

---

## Template Organization

Restaurant dashboard templates should be placed in a dedicated directory inside the templates folder.

Example structure:

templates/restaurant/

Typical templates include:

- Restaurant dashboard page
- Restaurant details page
- Menu listing page
- Orders listing page

All templates should extend the **base layout template** to maintain consistent navigation and styling across the application.

---

## Navigation

Restaurant staff should see navigation options relevant to their role.

Typical navigation options include:

- Dashboard
- Menu
- Orders

This ensures that restaurant staff can easily move between different sections of the system.

---

## Expected Outcome

After completing this task:

- Restaurant staff can log in and access their **restaurant dashboard**.
- They can **view restaurant details** associated with their account.
- They can **view the list of menu items** belonging to the restaurant.
- They can **view incoming customer orders**.

This task establishes the **foundation for restaurant-side operations** within the food delivery platform.

---

## Next Task

The next task focuses on **Menu Management**, where restaurant staff will be able to:

- Create menu items
- Set prices and availability
- Update menu items
- Delete menu items
- Manage the restaurant menu

