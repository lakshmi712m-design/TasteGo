Below is the **MD file content for Task 5** following the same project style and structure you are using.

---

# Task 5 — User Registration & Login

## Objective

The goal of this task is to implement a **basic authentication system** for the platform.
Users must be able to **register, log in, and maintain a session** while using the system.

Since this platform supports multiple roles (Admin, Restaurant Staff, Delivery Partner, Customer), all users will be stored in a **single user system**, and their **role will determine their access and permissions**.

This task introduces essential backend concepts such as:

* User registration
* Login authentication
* Password hashing
* Session management
* Basic validation

Authentication is a **critical component** of any application because it ensures that only authorized users can access the system.

---

# Understanding Authentication in the Platform

Before implementing authentication, it is important to understand **how users interact with the system**.

Every user must:

1. Register an account
2. Log in using credentials
3. Maintain a session while using the application
4. Log out when finished

Once logged in, the system must **remember the user** until they log out or the session expires.

---

# Types of Users in the System

Although the system contains multiple roles, the **authentication process remains the same for all users**.

The system supports the following roles:

* Admin
* Restaurant Staff
* Delivery Partner
* Customer

Each user logs in using the **same login form**, but after login the system identifies their role and grants the appropriate access.

---

# Registration Flow

The registration process allows a new user to create an account in the system.

During registration, the user provides basic information such as:

* Name
* Email address
* Password
* Confirm password

When the registration form is submitted:

1. The server validates the input fields.
2. The system checks whether the email already exists.
3. The password is securely hashed.
4. A new user record is created.
5. The user can then log in using their credentials.

---

# Password Security

Passwords must **never be stored in plain text**.

Instead, the password should be **hashed before storing it in the database**.

Hashing converts the password into a secure format that cannot easily be reversed.

When a user logs in:

* The entered password is hashed
* The hashed value is compared with the stored password

This ensures the system remains secure even if the database is compromised.

---

# Login Flow

The login system allows existing users to access the platform.

The user enters:

* Email
* Password

The system performs the following steps:

1. Validate the submitted fields.
2. Find the user associated with the email.
3. Verify the password using the stored hash.
4. If the credentials are correct, the user is logged in.
5. A session is created for the user.

If the credentials are incorrect, the user receives an error message.

---

# Session Management

After a successful login, the application creates a **session** for the user.

A session allows the application to remember:

* The user's identity
* The user's role
* Whether the user is logged in

Session data is typically stored temporarily and is used to protect pages that require authentication.

For example:

* Admin pages should only be accessible to admins
* Restaurant dashboards should only be accessible to restaurant staff
* Customer pages should only be accessible to customers

---

# Logout Process

The logout functionality removes the user session from the application.

When the user logs out:

1. The session is cleared.
2. The user is redirected to the login page.
3. The user must log in again to access protected pages.

This ensures that users cannot access the system after ending their session.

---

# Validation Rules

To maintain data integrity and avoid errors, basic validation rules must be implemented.

Registration validation includes:

* Name must not be empty
* Email must not be empty
* Password must not be empty
* Password and confirm password must match

Login validation includes:

* Email must not be empty
* Password must not be empty

If validation fails, the system should display **simple and clear error messages**.

---

# Flash Messages

Flash messages are used to show feedback to users.

Examples include:

* Registration successful
* Login successful
* Invalid email or password
* Logout successful

Flash messages improve the **user experience by providing clear feedback** after actions are performed.

---

# Authentication Pages

This task requires the following pages to be implemented.

Registration Page

Allows new users to create an account.

Login Page

Allows existing users to log in.

Logout Action

Clears the session and redirects the user.

These pages will use **Jinja2 templates** and extend the common layout defined in `base.html`.

---

# Expected Outcome of This Task

After completing this task:

* Users will be able to **register accounts**
* Users will be able to **log into the system**
* Passwords will be **securely hashed**
* The system will **create sessions for logged-in users**
* Users will be able to **log out safely**

This authentication system becomes the **foundation for role-based access control** in the upcoming tasks.

---

# What Will Be Implemented in the Next Task

The next task will focus on **Navigation & Layout**.

It will introduce:

* A common navigation bar
* Role-based menu items
* Flash message display
* Footer layout

This will improve the **overall user interface and navigation experience** across the application.
