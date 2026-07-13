# Task 9 — Restaurant Management

## Objective

The objective of this task is to allow the **admin to manage restaurants on the platform**. Restaurants are an essential part of the food delivery system because they provide the food that customers order.

In this task, the admin will be able to:

- Add new restaurants
- Edit restaurant details
- Activate or deactivate restaurants
- View the list of all restaurants

This functionality allows the platform to maintain an organized and controlled list of restaurants available for customers.

---

## Understanding Restaurant Management

In a food delivery platform, restaurants must first be registered in the system before customers can see them.

Restaurant management ensures that:

- Only valid restaurants appear on the platform
- Restaurant information is accurate
- Restaurants can be temporarily disabled if needed

The admin is responsible for maintaining this data.

---

## Restaurant Listing Page

The restaurant listing page allows the admin to view **all restaurants registered in the system**.

This page provides a quick overview of available restaurants and their current status.

Typical information shown on this page includes:

- Restaurant name
- Restaurant address
- Location information
- Status (Active or Inactive)

From this page, the admin should also be able to navigate to:

- Add a new restaurant
- Edit an existing restaurant

The listing page acts as the **central view for restaurant management**.

---

## Adding a Restaurant

Admins must be able to add new restaurants to the platform.

When creating a restaurant, the admin should provide basic information such as:

- Restaurant name
- Address
- Location details

Once the form is submitted, the system should:

1. Validate the required fields.
2. Store the restaurant information in the database.
3. Set the restaurant status to active by default.

After successful creation, the new restaurant should appear in the restaurant listing page.

---

## Editing Restaurant Details

The admin should also be able to update restaurant information when necessary.

Editing a restaurant allows the admin to modify details such as:

- Restaurant name
- Address
- Location information

When the edit form is submitted, the system should update the restaurant record with the new information.

This ensures that restaurant information remains **accurate and up to date**.

---

## Activating and Deactivating Restaurants

There may be situations where a restaurant needs to be temporarily removed from customer visibility without deleting it from the system.

For example:

- The restaurant may be closed temporarily
- The restaurant may be under review
- The restaurant may be unavailable for deliveries

To handle this, each restaurant should have a **status field** indicating whether it is active or inactive.

If the restaurant is inactive:

- It should not appear in customer restaurant listings.
- It should remain in the admin panel for management.

Admins should be able to **activate or deactivate restaurants** from the management interface.

---

## Access Control

Restaurant management operations must only be accessible to **admin users**.

Other roles such as:

- Restaurant staff
- Delivery partners
- Customers

should not be able to add, edit, or deactivate restaurants.

All restaurant management routes should verify that the logged-in user has the **admin role** before allowing access.

---

## Template Structure

Restaurant management templates should be placed inside the **admin templates directory**.

This helps maintain clear separation between admin features and other user interfaces.

Typical templates may include:

- Restaurant listing page
- Add restaurant form
- Edit restaurant form

All templates should extend the **base layout template** so that the application maintains a consistent design.

---

## Validation Rules

Basic validation should be applied when creating or updating restaurants.

Examples include:

- Restaurant name must not be empty
- Address must not be empty
- Location information should be provided

If validation fails, the system should display clear error messages.

---

## Expected Outcome

After completing this task:

- Admins will be able to **view the list of restaurants**.
- Admins will be able to **add new restaurants**.
- Admins will be able to **edit restaurant details**.
- Admins will be able to **activate or deactivate restaurants**.
- Restaurant management will be restricted to **admin users only**.

This functionality allows the platform to **maintain and control the restaurants available to customers**.

---

## Next Task

The next task will implement **Delivery Partner Management**.

Admins will be able to:

- Add delivery partners
- Assign delivery areas
- Activate or deactivate delivery partners
- Manage the delivery partner listing page
