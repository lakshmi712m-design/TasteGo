# Task 7 — Role Identification

## Objective

The objective of this task is to enable the system to **identify the role of the logged-in user** and control access to different parts of the application based on that role.

In a multi-role system like this food delivery platform, not every user should have access to the same features. For example:

* Admin users should manage restaurants and delivery partners.
* Restaurant staff should manage menus and orders.
* Delivery partners should see assigned deliveries.
* Customers should browse restaurants and place orders.

This task introduces the concept of **role-based behavior**, where the system determines what a user can see and do depending on their assigned role.

---

# Understanding Role-Based Systems

In many real-world platforms, users belong to different categories or roles. Each role has a **specific set of responsibilities and permissions**.

Instead of creating separate authentication systems for each role, all users are stored in the same user system, and a **role attribute** is used to identify their type.

When a user logs in, the system retrieves their role and stores it in the session. The application then uses this information to:

* Control page access
* Display role-specific navigation options
* Redirect users to the appropriate dashboard

This approach keeps the authentication system simple while allowing flexible control over application behavior.

---

# Storing User Role

Each user account contains a **role value** that identifies the type of user.

Possible roles in the system include:

Admin
Responsible for platform management.

Restaurant Staff
Responsible for managing restaurant menus and orders.

Delivery Partner
Responsible for delivering food orders.

Customer
Responsible for browsing restaurants and placing orders.

The role value is saved during user registration or account creation.

---

# Identifying Logged-In User Role

After a successful login, the application must remember the identity of the user.

This is done using **session management**.

The session typically stores basic user information such as:

* User ID
* User name
* User role

Storing the role in the session allows the system to quickly determine what the user is allowed to access without repeatedly querying the database.

For example, if the role stored in the session is **admin**, the system knows that the user can access administrative pages.

---

# Role Checks in Routes

Once the role is stored in the session, the application must verify the role before allowing access to certain routes.

Each protected route should perform a simple check to confirm that the user has the correct role.

For example:

Admin routes should only allow access if the session role is **admin**.

Restaurant routes should only allow access if the session role is **restaurant_staff**.

Delivery partner routes should only allow access if the session role is **delivery_partner**.

Customer routes should only allow access if the session role is **customer**.

If a user tries to access a page that does not belong to their role, the system should prevent access and redirect them to an appropriate page.

---

# Redirecting Users After Login

After logging in successfully, users should be redirected to their **role-specific dashboard**.

Examples include:

Admin → Admin dashboard

Restaurant Staff → Restaurant dashboard

Delivery Partner → Delivery dashboard

Customer → Customer dashboard

This ensures that users immediately land on the part of the system that is relevant to their role.

---

# Protecting Unauthorized Access

It is important to prevent users from manually navigating to restricted URLs.

For example, a customer should not be able to access admin pages by typing the admin URL in the browser.

To prevent this, each route must check:

1. Whether the user is logged in.
2. Whether the user has the correct role.

If these checks fail, the user should be redirected to the login page or a safe page such as their dashboard.

---

# Logout Functionality

The logout process removes the user's session from the system.

When a user logs out:

* The session data is cleared.
* The user is redirected to the login page.

This ensures that no protected pages can be accessed after logout unless the user logs in again.

Logout functionality is important for maintaining **session security**, especially when multiple users share the same device.

---

# Validation and Error Handling

Basic validation should also be applied when working with user sessions.

Examples include:

If a user attempts to access a protected page without being logged in, the system should redirect them to the login page.

If a user attempts to access a page that belongs to a different role, the system should block the request and show a proper message or redirect.

These checks help maintain **system security and predictable behavior**.

---

# Expected Outcome of This Task

After completing this task:

* The system will store the **user role** in the session after login.
* The application will identify the **logged-in user's role**.
* Routes will perform **basic role checks**.
* Users will be **redirected to role-specific dashboards** after login.
* Unauthorized access to protected pages will be prevented.
* Users will be able to **log out and clear their session**.

This functionality forms the **foundation for role-based access control** throughout the application.

---

# What Will Be Implemented in the Next Task

The next task focuses on **Admin Dashboard Features**.

It will include:

* Creating the admin dashboard page
* Viewing all users
* Viewing restaurants
* Viewing delivery partners

This will allow the admin to start **managing the platform data**.
