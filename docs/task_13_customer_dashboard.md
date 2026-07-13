# Task 13 — Customer Dashboard

## Objective

The objective of this task is to create a **dashboard for customers** where they can explore restaurants, view available menus, and access their profile information.

Customers are the primary users of the food delivery platform. They need an easy and intuitive interface to browse nearby restaurants, check food items, and manage their account information.

In this task, customers will be able to:

- Access a customer dashboard after login
- View nearby restaurants
- View restaurant menus
- View their profile details

This dashboard will serve as the **starting point for customers to interact with the food delivery system**.

---

## Understanding the Customer Dashboard

The customer dashboard is the **main interface for users who want to order food**.

Unlike admin or restaurant dashboards that focus on management, the customer dashboard focuses on **exploration and ordering**.

Customers should be able to quickly:

- Discover restaurants available on the platform
- Explore menu items offered by those restaurants
- Check their own account details

This ensures that the customer experience is **simple, fast, and user-friendly**.

---

## Customer Home Page

The customer home page acts as the **landing page after a customer logs into the system**.

This page should provide:

- A list of nearby restaurants
- Quick navigation to explore restaurant menus
- Access to customer profile details

The purpose of this page is to allow customers to **quickly find restaurants and begin the food ordering process**.

---

## Viewing Nearby Restaurants

Customers should be able to view a list of restaurants that are available on the platform.

The restaurant listing page should display basic restaurant information such as:

- Restaurant name
- Restaurant address
- Location

Only **active restaurants** should appear in this listing.

This ensures that customers only see restaurants that are currently available to accept orders.

The listing page should act as the **entry point for customers to explore restaurant menus**.

---

## Viewing Restaurant Menu

When a customer selects a restaurant, they should be able to view the menu items offered by that restaurant.

The restaurant menu page should display:

- Menu item name
- Price
- Availability status

Only items marked as **available** should appear as orderable for customers.

This allows customers to browse food options and decide what they want to order.

The actual ordering functionality will be implemented in the **next task**.

---

## Viewing Customer Profile Details

Customers should also be able to view their profile information.

The profile page should display information such as:

- Customer name
- Email address
- Account creation date

The purpose of this page is to allow customers to **review their account details**.

Editing profile information is not required at this stage and can be added later if needed.

---

## Access Control

The customer dashboard must only be accessible to users with the role **customer**.

Other roles such as:

- Admin
- Restaurant staff
- Delivery partner

should not be able to access customer dashboard pages.

All customer-related routes must verify that the logged-in user has the **customer role** before allowing access.

---

## Template Organization

Customer dashboard templates should be placed inside a dedicated directory inside the templates folder.

Example structure:

templates/customer/

Typical templates include:

- Customer dashboard page
- Restaurant listing page
- Restaurant menu page
- Customer profile page

All templates should extend the **base layout template** to maintain consistent navigation and styling across the application.

---

## Navigation

Customers should see navigation options relevant to their role.

Typical navigation options include:

- Home
- Restaurants
- Profile

This ensures customers can easily move between different sections of the system.

---

## Expected Outcome

After completing this task:

- Customers can log in and access their **customer dashboard**.
- They can **view nearby restaurants available on the platform**.
- They can **view menu items offered by restaurants**.
- They can **view their profile information**.

This task establishes the **foundation of the customer experience** in the food delivery platform.

---

## Next Task

The next task focuses on **Food Ordering**, where customers will be able to:

- Add food items to a cart
- Update item quantities
- Remove items from the cart
- Place orders
- View order status
