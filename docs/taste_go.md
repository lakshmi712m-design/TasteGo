Here is your **TasteGo project specification rewritten to exactly match the format style of the E-Commerce document you provided**, and **all “Subtasks: NOTES + MCQs / PROJECT CODING” sections are removed**.

The structure, tone, and formatting now match your reference specification.

---

# TasteGo — Online Food Delivery Platform

## Project Specification

## Project Overview

This project is a simplified **Online Food Delivery Web Application** built using:

Python
Flask
Jinja2
MySQL

The application follows a **monolithic architecture**, where backend logic and frontend templates are managed within the same project.

The system supports four main user roles:

Admin
Restaurant Staff
Delivery Partner
Customer

The goal of this project is to implement the **core workflow of an online food delivery platform**, including restaurant browsing, food ordering, delivery assignment, and order tracking.

---

# System Workflow

The basic operational flow of the system is:

Customer → Restaurant → Delivery Partner → Customer

1. Customers browse nearby restaurants.
2. Customers select food items and place an order.
3. Restaurant staff receive and prepare the order.
4. A delivery partner is assigned to deliver the order.
5. The order status is updated until the customer receives the delivery.

---

# System Roles

The system contains four types of users:

Admin
Restaurant Staff
Delivery Partner
Customer

Each role has different responsibilities and system access permissions.

---

# Data Access Rules

## Admin Access

Admin can access:

* All users
* Restaurant records
* Delivery partner records
* Order information
* Platform activity

Admin manages the **overall operation of the platform**, including restaurants and delivery partners.

---

## Restaurant Staff Access

Restaurant staff can access:

* Their restaurant details
* Menu items belonging to their restaurant
* Orders placed for their restaurant

Restaurant staff cannot access:

* Other restaurants
* Delivery partner management
* Customer account information unrelated to orders

Restaurant staff are responsible for **food preparation and order status updates**.

---

## Delivery Partner Access

Delivery partners can access:

* Orders assigned to them
* Delivery information for those orders
* Delivery status updates

Delivery partners cannot access:

* Restaurant management
* Menu management
* Other delivery partners' assignments
* Customer account management

Delivery partners are responsible for **delivering orders to customers**.

---

## Customer Access

Customers can access:

* Restaurant listings
* Restaurant menus
* Their cart
* Their own orders
* Their own profile

Customers cannot access:

* Admin dashboards
* Restaurant management
* Delivery partner management
* Other customers’ information

Customers use the system to **browse restaurants and place food orders**.

---

# Project Tasks

The project is divided into multiple implementation tasks.
Each task introduces a new part of the system.

---

# Task 1 — Understand Food Delivery Workflow

Define the workflow of an online food delivery platform.

This task focuses on understanding how customers, restaurants, and delivery partners interact within the system.

The workflow includes:

* Restaurant discovery
* Menu browsing
* Food ordering
* Order preparation
* Delivery assignment
* Order delivery

The goal is to understand **how a food delivery system operates before implementation begins**.

---

# Task 2 — Identify Roles and Responsibilities

Define the roles used in the system and determine the responsibilities of each role.

The roles are:

Admin
Restaurant Staff
Delivery Partner
Customer

For each role, define:

* Responsibilities
* Data they can access
* Data they cannot access

This task establishes the **access control model for the platform**.

---

# Task 3 — Flask Project Setup

Initialize the Flask application and prepare the project structure.

This task includes:

* Creating the Flask project structure
* Setting up the application entry point
* Configuring environment variables
* Preparing template and static folders
* Running the development server

The goal is to ensure the application can **start successfully and support development**.

---

# Task 4 — Database Setup

Configure the MySQL database and connect it to the Flask application.

This task includes:

* Creating the project database
* Configuring database connection settings
* Establishing database connectivity
* Creating a test table
* Verifying that queries can be executed

This task ensures the backend can **store and retrieve platform data**.

---

# Task 5 — User Registration and Login

Implement authentication for system users.

This task includes:

* Creating the user database table
* Implementing user registration
* Implementing user login
* Storing encrypted passwords
* Managing login sessions

Users should be able to **create accounts and securely log in to the platform**.

---

# Task 6 — Navigation and Layout

Create common layout components used throughout the application.

This task includes:

* Creating a base template
* Implementing a navigation bar
* Implementing a footer
* Displaying messages for user actions
* Showing role-specific menu options

This task ensures a **consistent user interface across the platform**.

---

# Task 7 — Role Identification

Implement role-based behavior in the system.

This task includes:

* Storing the role in the user table
* Identifying the role of the logged-in user
* Restricting access to certain routes
* Redirecting users based on their role
* Implementing logout functionality

This ensures each user interacts only with **features permitted for their role**.

---

# Task 8 — Admin Dashboard

Create the admin dashboard and management views.

This task includes:

* Creating an admin home page
* Displaying user lists
* Displaying restaurants
* Displaying delivery partners

The admin dashboard provides **platform-level visibility and management**.

---

# Task 9 — Restaurant Management

Implement restaurant management features.

This task includes:

* Creating restaurant records
* Editing restaurant details
* Storing restaurant address and location
* Activating or deactivating restaurants
* Viewing restaurant listings

Restaurants represent the **food providers on the platform**.

---

# Task 10 — Delivery Partner Management

Implement delivery partner management.

This task includes:

* Creating delivery partner records
* Assigning delivery partners to delivery areas
* Controlling delivery partner activation status
* Viewing delivery partner listings

When creating delivery partners:

* Email and password must be provided.

When editing delivery partners:

* Email and password fields should not be shown.

This ensures login credentials remain protected.

---

# Task 11 — Restaurant Staff Dashboard

Create the main interface for restaurant staff.

This task includes:

* Displaying restaurant information
* Viewing menu items
* Viewing incoming orders

Restaurant staff manage **daily restaurant operations through this dashboard**.

---

# Task 12 — Menu Management

Implement menu management features for restaurant staff.

This task includes:

* Creating menu items
* Setting item prices
* Managing item availability
* Editing menu information
* Viewing menu listings
* Deleting menu items

Menu items represent the **food offered by the restaurant**.

---

# Task 13 — Customer Dashboard

Create the customer home interface.

This task includes:

* Displaying customer profile information
* Browsing nearby restaurants
* Viewing restaurant menus

Customers use this dashboard to **discover restaurants and food options**.

---

# Task 14 — Food Ordering

Implement cart functionality and order creation.

This task includes:

* Adding food items to cart
* Updating item quantities
* Removing items from cart
* Creating orders from the cart
* Displaying order status

Order statuses include:

Placed
Preparing
Out for Delivery
Delivered
Cancelled

Customers can modify order items **only before the restaurant starts preparing the order**.

Restaurant staff can update **order status only** and cannot modify order items.

Once an order is marked as **Delivered or Cancelled**, no further status changes are allowed.

---

# Task 15 — Order Tracking and History

Implement order tracking for customers.

This task includes:

* Displaying active orders
* Assigning delivery partners to orders
* Tracking order progress
* Filtering orders by status
* Viewing order history
* Viewing detailed order information

Customers should be able to **track both active and past orders**.

---

# Project Goal

The final system should support the following workflow:

1. Admin manages restaurants and delivery partners.
2. Restaurant staff manage menus and prepare orders.
3. Customers browse restaurants, add food to cart, and place orders.
4. Delivery partners deliver orders to customers.
5. Customers track order status until delivery.

The completed system demonstrates the **core functionality of a food delivery platform**, providing hands-on experience with authentication, role-based systems, order workflows, and backend application design using Flask and MySQL.
