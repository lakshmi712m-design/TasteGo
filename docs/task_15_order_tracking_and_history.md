# Task 15 — Order Tracking & History

## Objective

The objective of this task is to allow customers to **track their active orders and view their past order history**. This feature provides transparency to customers by showing the current progress of their orders and maintaining a record of previously placed orders.

In addition to order tracking, this task also introduces **delivery partner assignment**, which allows orders to be linked with delivery partners responsible for delivering them.

Customers will be able to:

- View active orders
- Track order progress
- Filter orders by status
- View past order history
- View detailed information for each order

The system will also support assigning a **delivery partner to an order** so that deliveries can be managed properly.

---

## Understanding Order Tracking

Order tracking is an essential feature in any food delivery platform. After placing an order, customers want to know:

- Whether the restaurant has started preparing the food
- When the food is out for delivery
- When the order has been delivered

The order tracking system helps provide **real-time visibility of the order lifecycle**.

Orders move through different stages such as:

- Placed
- Preparing
- Out for Delivery
- Delivered
- Cancelled

Customers should be able to see the **current status of their orders** from their dashboard.

---

## Orders Section on Customer Dashboard

The customer dashboard should include an **orders section** where customers can view their order activity.

This section should show:

- Active orders
- Recent orders
- Order status indicators

Active orders should be displayed prominently so that customers can easily monitor ongoing deliveries.

---

## Viewing Active Orders

Active orders are orders that are still in progress.

Orders should be considered active if their status is:

- Placed
- Preparing
- Out for Delivery

Customers should be able to see all their active orders along with important details such as:

- Order ID
- Restaurant name
- Order status
- Order time

This allows customers to quickly understand the progress of their order.

---

## Delivery Partner Assignment

Each order should eventually be assigned to a **delivery partner** who will deliver the order to the customer.

When a delivery partner is assigned to an order, the system should link the order with the corresponding delivery partner record.

This ensures that the platform knows **who is responsible for delivering each order**.

Delivery partner assignment may be handled by the system or by an admin/staff action depending on implementation.

Once assigned, the delivery partner becomes responsible for delivering the order to the customer.

---

## Tracking Order Progress

Customers should be able to track the current progress of their orders.

The order status should be clearly visible and updated as the order moves through different stages.

Typical order flow:

Placed → Preparing → Out for Delivery → Delivered

If an order is cancelled, the status should be displayed as **Cancelled**.

Tracking should help customers easily determine the **current stage of their order**.

---

## Filtering Orders by Status

Customers should be able to filter their orders based on status.

Examples of filters include:

- Active orders
- Delivered orders
- Cancelled orders

Filtering allows customers to quickly find specific orders without browsing through their entire order history.

---

## Viewing Order History

Order history represents **previously completed or cancelled orders**.

Orders should be considered part of history if their status is:

- Delivered
- Cancelled

The order history page should display key information such as:

- Order ID
- Restaurant name
- Order date
- Final order status

This allows customers to review their previous purchases and order activity.

---

## Order Details Page

Customers should also be able to open a detailed view of any order.

The order details page should display information such as:

- Order ID
- Restaurant name
- Ordered items
- Item quantities
- Item prices
- Total order amount
- Order status
- Delivery partner (if assigned)

This detailed view helps customers understand exactly what they ordered and track the full progress of the order.

---

## Access Control

Order tracking features must only be accessible to **customers who placed the orders**.

Customers should only be able to view:

- Their own orders
- Their own order history

Other users such as:

- Admin
- Restaurant staff
- Delivery partners

should not be able to view customer order history unless explicitly required by system functionality.

All order tracking routes must verify that the logged-in user is the **owner of the order**.

---

## Template Organization

Order tracking templates should be placed inside the **customer templates directory**.

Typical templates may include:

- Orders listing page
- Order details page
- Order history page

All templates should extend the **base layout template** to maintain consistent design and navigation throughout the application.

---

## Expected Outcome

After completing this task:

- Customers will be able to **view their active orders**.
- Customers will be able to **track the progress of their orders**.
- Orders can be **assigned to delivery partners**.
- Customers will be able to **filter orders by status**.
- Customers will be able to **view their order history**.
- Customers will be able to **view detailed order information**.

This task completes the **customer order lifecycle**, allowing users to monitor and review their orders from placement to delivery.
