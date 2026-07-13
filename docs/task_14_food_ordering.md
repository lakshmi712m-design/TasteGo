# Task 14 — Food Ordering

## Objective

The objective of this task is to implement the **core food ordering functionality** for customers. This feature allows customers to select food items from restaurant menus, add them to a cart, modify quantities, and place orders.

Once an order is placed, the system will track the order status as it moves through different stages such as preparation and delivery.

Customers will be able to:

- Add food items to a cart
- Update the quantity of items in the cart
- Remove items from the cart
- Place an order
- View the order status
- Edit the order before preparation begins

Restaurant staff will be able to **update the order status**, but they will not be allowed to modify the order details.

---

## Understanding the Food Ordering Process

The food ordering process is one of the most important workflows in a food delivery platform.

The typical workflow is:

Customer selects food → Adds items to cart → Places order → Restaurant prepares food → Delivery partner delivers order → Customer receives food

To support this workflow, the system must manage **cart data, order records, order items, and order status updates**.

---

## Shopping Cart System

Before placing an order, customers need a temporary space where they can collect the items they want to purchase.

This temporary space is called a **cart**.

The cart allows customers to:

- Add multiple food items
- Modify quantities
- Remove items they no longer want
- Review the total order before placing it

The cart should only contain items from **one restaurant at a time** to simplify order processing.

If a customer attempts to add items from a different restaurant, the system should handle it appropriately by clearing the existing cart or preventing the addition.

---

## Adding Items to the Cart

Customers should be able to add menu items to their cart directly from the restaurant menu page.

When adding an item, the system should:

- Store the menu item
- Store the quantity
- Associate the item with the customer session

If the item already exists in the cart, the system should **increase the quantity instead of creating a duplicate entry**.

This ensures that the cart remains organized and easy to manage.

---

## Updating Item Quantity

Customers should be able to modify the quantity of items already present in the cart.

For example:

- Increase the number of items
- Reduce the number of items

If the quantity is reduced to zero, the system should remove that item from the cart.

This allows customers to adjust their order before finalizing it.

---

## Removing Items from the Cart

Customers should also be able to remove items from the cart completely.

Removing an item should:

- Delete the item from the cart
- Update the cart total

This gives customers full control over their order before placing it.

---

## Placing an Order

Once the customer confirms the cart contents, they should be able to place an order.

When the order is placed, the system should:

1. Create a new order record.
2. Associate the order with the customer.
3. Associate the order with the restaurant.
4. Store all order items and quantities.
5. Set the initial order status to **Placed**.

After the order is created, the cart should be cleared.

This ensures the customer starts with an empty cart for future orders.

---

## Order Status System

Each order must have a **status** that represents its current stage in the process.

Possible order statuses include:

- Placed
- Preparing
- Out for Delivery
- Delivered
- Cancelled

The status helps both customers and restaurants track the progress of the order.

---

## Editing an Order

Customers should be allowed to modify their order **only before the restaurant starts preparing it**.

Customers may change:

- Item quantities
- Items included in the order

Once the restaurant changes the order status to **Preparing**, customers should no longer be able to edit the order.

This rule ensures that restaurants are not affected after they begin preparing the food.

---

## Restaurant Staff Order Controls

Restaurant staff are responsible for updating the order status as the order progresses.

They can change the order status through stages such as:

Placed → Preparing → Out for Delivery

However, restaurant staff **cannot modify the order contents**, including items or quantities.

Their responsibility is limited to **status updates only**.

---

## Final Status Restrictions

Once an order reaches one of the final states, it must not be changed again.

Final states include:

- Delivered
- Cancelled

After an order reaches either of these statuses:

- No further status updates should be allowed
- The order should be treated as complete

This prevents accidental changes to completed orders.

---

## Access Control

The ordering functionality must enforce role-based access control.

Customers should be able to:

- Add items to cart
- Manage cart items
- Place orders
- Edit orders before preparation

Restaurant staff should only be able to:

- View incoming orders
- Update order status

Other roles should not be allowed to modify order data.

---

## Template Organization

Food ordering templates should be placed inside the **customer templates directory**.

Typical templates may include:

- Cart page
- Order review page
- Order status page

These templates should extend the **base layout template** to maintain consistent design and navigation.

---

## Validation Rules

Basic validation should be applied throughout the ordering process.

Examples include:

- Cart cannot be empty when placing an order
- Item quantity must be valid
- Customers cannot edit orders after preparation begins
- Restaurant staff cannot modify order contents

Clear error messages should be shown whenever an action is not allowed.

---

## Expected Outcome

After completing this task:

- Customers will be able to **add items to a cart**.
- Customers will be able to **update or remove items from the cart**.
- Customers will be able to **place food orders**.
- Orders will move through **defined status stages**.
- Customers will be able to **edit orders before preparation begins**.
- Restaurant staff will be able to **update order status only**.

This task introduces the **core ordering functionality of the food delivery platform**.

---

## Next Task

The next task focuses on **Order Tracking and History**, where customers will be able to:

- Track active orders
- View delivery progress
- Filter orders by status
- View past order history
