# Task 6 — Navigation & Layout

## Objective

The objective of this task is to create a **consistent layout structure for the entire application**. Instead of writing full HTML code for every page, we will define **reusable layout components** that can be shared across all templates.

This task introduces an important concept used in most web applications: **template inheritance**.

By creating common layout components such as a **navbar, footer, and base template**, we ensure that all pages maintain a **uniform structure and design**.

This approach improves:

* Code organization
* Reusability
* Maintainability
* Development speed

---

# Why Layout Structure Is Important

In a real application, many pages share the same elements:

* Navigation bar
* Footer
* Flash messages
* Page container layout

If we repeat the same HTML code in every page, the project becomes:

* Hard to maintain
* Difficult to update
* Prone to duplication

For example, if the navigation menu changes, we would have to update **every page manually**.

Instead, we create a **base layout template** that all pages extend.

This ensures that common elements are defined **only once**.

---

# Template Inheritance in Jinja2

Flask uses **Jinja2** as its templating engine.

Jinja2 provides a feature called **template inheritance**, which allows templates to extend a base layout.

The base template defines the **common page structure**, and child templates only provide the **content specific to that page**.

This results in a cleaner and more structured template system.

The base layout usually contains:

* HTML document structure
* Navigation bar
* Flash message section
* Main content area
* Footer

Each page then fills in the **content block** defined in the base template.

---

# Base Template

The **base template** acts as the main layout for the entire application.

It defines the core HTML structure that all pages will inherit.

Typical responsibilities of the base template include:

* HTML head section
* Linking CSS files
* Defining the navigation bar
* Providing a content block
* Displaying flash messages
* Including the footer
* Linking JavaScript files

All other templates will extend this base layout using Jinja2 inheritance.

This ensures that every page follows the same visual structure.

---

# Navigation Bar

The navigation bar is one of the most important components of the application interface.

It provides users with quick access to key sections of the system.

The navigation bar should include:

* Application name or logo
* Links to important pages
* Login and logout actions
* Role-based navigation options

The navigation bar must be designed in a **reusable template** so it can be included in multiple pages.

---

# Role-Based Menu Items

Since the platform supports multiple roles, the navigation menu must change depending on the **logged-in user’s role**.

Different users should see different navigation options.

For example:

Admin users may see options related to:

* Dashboard
* Restaurants
* Delivery partners
* Users management

Restaurant staff may see options related to:

* Restaurant dashboard
* Menu management
* Incoming orders

Delivery partners may see options related to:

* Assigned deliveries
* Delivery status

Customers may see options related to:

* Restaurants
* Cart
* Orders
* Profile

This approach ensures that users only see **relevant features**.

---

# Flash Message Display

Flash messages provide **feedback to users** after actions are performed.

Examples include:

* Login successful
* Registration successful
* Invalid credentials
* Logout successful
* Form validation errors

Flash messages are stored temporarily and displayed on the next page load.

The layout should include a dedicated section where these messages appear so users receive **clear feedback** after performing actions.

---

# Footer

The footer is another reusable component included in all pages.

The footer typically contains:

* Application name
* Copyright information
* Optional links or notes

Although simple, the footer helps maintain a **consistent page structure** across the application.

---

# Template Organization

To maintain a clean structure, templates should be organized into logical folders.

The main templates directory will contain shared layout components and common templates.

Example organization:

Shared layout templates:

* base template
* navigation bar template
* footer template

Role-specific templates:

* admin templates
* authentication templates
* other role-specific pages

This structure keeps the project **organized and easy to navigate**.

---

# Static Assets

The layout will also reference static assets stored in the **static directory**.

These assets include:

CSS files
Used for styling the application interface.

JavaScript files
Used for small interactive behaviors such as form validation or UI enhancements.

Separating static assets from templates keeps the project **clean and scalable**.

---

# User Experience Considerations

The layout should aim to provide a **simple and intuitive user experience**.

Key considerations include:

Clear navigation
Users should easily understand where to go.

Consistent design
All pages should follow the same structure.

Readable messages
Flash messages should be clearly visible.

Minimal complexity
The UI should remain simple since this project focuses mainly on backend learning.

---

# Expected Outcome of This Task

After completing this task:

* The application will have a **shared base layout**
* All templates will extend the base template
* The application will include a **reusable navigation bar**
* The layout will display **flash messages**
* The system will include a **footer component**
* Navigation menus will adjust based on **user roles**

This task establishes the **foundation for all user interfaces** in the project.

---

# What Will Be Implemented in the Next Task

The next task will introduce **Role Identification**.

It will include:

* Storing user roles in the system
* Identifying the role of the logged-in user
* Protecting routes based on role
* Redirecting users to their appropriate dashboards
* Implementing logout functionality

This will enable the system to enforce **role-based access control** across the application.
