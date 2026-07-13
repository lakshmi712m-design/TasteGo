# Task 2: Identify Roles & Responsibilities

## 🎯 Objective of Task

Create detailed documentation of Admin responsibilities, Restaurant staff responsibilities, Delivery partner responsibilities, Customer responsibilities, and clearly define what data each role can see vs cannot see to establish role-based access control boundaries for the food delivery platform.

## Admin Responsibilities

Admin users manage the entire platform operations:

- View all users across all roles
- View restaurants list
- View delivery partners list
- Add/edit restaurant details (including address & location)
- Activate/deactivate restaurants
- Add delivery partner (with Email ID and Confirm password for login)
- Assign delivery partner to delivery area
- Activate/deactivate delivery partner
- Restaurant listing page with all restaurants
- Delivery partner listing page with all partners

## Restaurant Staff Responsibilities

Restaurant staff manage their specific restaurant operations:

- View restaurant details
- View menu items
- View incoming orders assigned to their restaurant
- Update order status (Placed → Preparing → Out for Delivery)

**Important**: Restaurant staff cannot edit order items or quantities - only status updates permitted.

## Delivery Partner Responsibilities

Delivery partners handle assigned deliveries:

- View assigned orders in their delivery area
- Update delivery status (Out for Delivery → Delivered)
- Track order progress for their assigned deliveries

Delivery partners only interact with orders assigned to their specific delivery area.

## Customer Responsibilities

Customers handle their ordering and tracking:

- View nearby restaurants
- View restaurant menus  
- View profile details
- Add food items to cart
- Update item quantity in cart
- Remove items from cart
- Place orders
- View order status
- Edit orders (only before restaurant starts preparing)
- View active orders
- View order history with status filters

## Data Each Role Can See

**Admin can see:**
- All registered users
- Complete restaurants list
- Complete delivery partners list
- All restaurant details
- All delivery partner details and areas

**Restaurant Staff can see:**
- Their own restaurant details
- Their own menu items
- Incoming orders for their restaurant only

**Delivery Partner can see:**
- Orders assigned to them only
- Customer delivery address for their orders
- Order status for their assigned deliveries

**Customer can see:**
- Nearby restaurants and menus
- Their own profile details
- Their own orders (active + history)
- Order status and tracking for their orders

## Data Each Role Cannot See

**Admin:** Full access - no restrictions

**Restaurant Staff cannot see:**
- Other restaurants data
- All delivery partners
- Customer personal details
- Other restaurants' orders

**Delivery Partner cannot see:**
- Restaurant menus
- Other delivery partners' orders
- Customer order history
- Restaurant internal operations

**Customer cannot see:**
- Restaurant internal data
- Delivery partner details
- Other customers' orders
- Admin management functions
- Restaurant staff operations

***

## 📝 Quick Notes Summary

1. **Admin = Platform Operator**: Full CRUD access to restaurants + delivery partners
2. **Restaurant Staff = Preparation**: Own restaurant + menu + incoming orders only
3. **Delivery Partner = Execution**: Assigned orders in their area only
4. **Customer = Consumer**: Own orders + public restaurant menus only
5. **Strict boundaries**: Each role sees only their operational data
6. **Special rule**: Delivery partner creation includes email/password, editing excludes them

***

## ❓ Multiple Choice Questions (MCQs)

**Q1: Which role can activate/deactivate restaurants?**
- A) Restaurant Staff
- B) Delivery Partner
- C) Customer
- D) Admin ✅

**Q2: What can restaurant staff NOT do with orders?**
- A) View incoming orders
- B) Update order status
- C) Edit order items/quantities ✅
- D) See their restaurant orders

**Q3: When creating delivery partners, which fields are required?**
- A) Name and phone only
- B) Email ID and Confirm password ✅
- C) Delivery area only
- D) Activation status only

**Q4: What can customers edit in orders?**
- A) Any time before delivery
- B) Only before restaurant starts preparing ✅
- C) Never after placing order
- D) Only after delivery partner is assigned

**Q5: Which role sees only orders assigned to their delivery area?**
- A) Admin
- B) Restaurant Staff
- C) Delivery Partner ✅
- D) Customer
