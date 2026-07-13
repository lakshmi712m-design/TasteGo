# Task 1: Understand Food Delivery Workflow

## 🎯 Objective of Task

Understand the complete end-to-end workflow of an online food delivery platform, identify the four primary user roles and their responsibilities, analyze problems solved by digital platforms vs traditional phone ordering, and define the project scope (what to build vs what to skip) to establish clear boundaries for the naive monolithic implementation.

## What is an Online Food Delivery Platform?

An online food delivery platform is a web or mobile application that connects customers with nearby restaurants and delivery services to order, track, and receive food without visiting the restaurant physically.

Customers browse restaurant menus, place orders online, and track delivery in real-time, while restaurants receive orders digitally and delivery partners pick up and deliver the food.

This eliminates traditional phone ordering limitations like menu unavailability, payment confusion, and lack of tracking.

## Who Uses the System and Why?

**Customers** use the platform to discover restaurants, view menus, order food conveniently, and track deliveries from home or office.

**Restaurants** use it to receive orders automatically, manage preparation workflows, and reach more customers without handling phone calls.

**Delivery Partners** accept delivery assignments, optimize routes, and complete deliveries to earn income.

**Admins** monitor platform operations, onboard restaurants/partners, and ensure smooth order flow between all parties.

## Real-life Flow: Customer → Restaurant → Delivery Partner → Customer

**Customer places order**: Browses nearby restaurants, selects menu items, adds to cart, confirms payment, order status becomes "Placed".

**Restaurant receives order**: Views incoming order details on dashboard, accepts/rejects, updates to "Preparing" when kitchen starts work.

**Delivery assignment**: When "Out for Delivery", admin or system assigns nearest available delivery partner based on area.

**Delivery completion**: Partner picks up from restaurant, delivers to customer location, marks "Delivered" — cycle complete.

## Common Problems in Phone-based Food Ordering

**No menu visibility**: Customers must call and ask what's available, leading to confusion and longer wait times.

**Order miscommunication**: Verbal orders result in wrong items, missing customizations, or quantity errors.

**No real-time tracking**: Customers have no idea when food leaves restaurant or arrives, causing repeated calls.

**Payment delays**: Cash handling issues, change problems, or restaurant card machine failures at delivery.

**No order history**: Repeat customers can't easily reorder favorites or track past orders.

## Project Scope Definition

### What We Will Build

**Core ordering workflow**: Customer menu browsing → cart → order placement → restaurant status updates → delivery tracking.

**Four complete roles**: Admin management, restaurant menu/orders, delivery partner assignment, customer dashboard/history.

**Basic location simulation**: "Nearby restaurants" via simple area matching, no real GPS/maps integration.

**Order lifecycle**: Full status flow (Placed→Preparing→Out for Delivery→Delivered/Cancelled) with edit restrictions.

**Role-based security**: Each role sees only their data; strict access controls via session checks.

### What We Will Skip (Keep Naive/Simple)

**No payments**: Orders placed without real transactions (focus on workflow, not Stripe/PayPal).

**No real-time features**: No WebSockets/Pusher for live tracking updates (simple page refreshes).

**No advanced location**: Basic area codes instead of Google Maps API or real-time GPS.

**No notifications**: No email/SMS/push (focus on web dashboard visibility).

**No scalability**: Single MySQL database, no Redis/caching/queues (monolithic simplicity).

**No mobile app**: Pure web application using Jinja2 templates and server-side rendering.

***

## 📝 Quick Notes Summary

1. **Platform connects three parties**: Customers order → Restaurants prepare → Delivery completes cycle.
2. **Phone ordering problems solved**: Menu access, tracking, accurate orders, digital payments.
3. **Strict rules maintain realism**: No edits after "Preparing", no status changes post-"Delivered".
4. **Educational focus**: Flask RBAC, MySQL models, session auth, Jinja2 role templates.
5. **Naive scope**: No APIs, payments, GPS, real-time — builds core backend fundamentals first.

***

## ❓ Multiple Choice Questions (MCQs)

**Q1: What is the first status when a customer places an order?**
- A) Preparing
- B) Out for Delivery  
- C) Placed ✅
- D) Delivered

**Q2: Who can edit order items/quantities after "Preparing" status?**
- A) Customer ✅
- B) Restaurant Staff
- C) Delivery Partner
- D) Admin

**Q3: What problem does online platform solve compared to phone ordering?**
- A) Food preparation ✅
- B) Menu visibility and tracking
- C) Driver hiring
- D) Restaurant licensing

**Q4: Which role assigns delivery partners to orders?**
- A) Customer
- B) Restaurant Staff
- C) Admin/System ✅
- D) Delivery Partner

**Q5: What does "naive monolithic approach" mean in this project?**
- A) Microservices architecture
- B) Backend + frontend in single Flask app ✅
- C) Separate React frontend
- D) Serverless functions
