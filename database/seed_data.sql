-- =============================================================================
-- Seed data. Run db_schema.sql first, then this file.
-- =============================================================================

-- connection_test
INSERT INTO connection_test (name) VALUES
    ('Sample Record One'),
    ('Sample Record Two'),
    ('Sample Record Three');

-- Restaurants (ids 1,2,3)
INSERT INTO restaurants (name, address, location, status) VALUES
    ('The Good Bite', '123 Main Street', 'Downtown', 'active'),
    ('Pizza Corner', '456 Oak Avenue', 'Midtown', 'active'),
    ('Curry House', '789 Park Road', 'West Side', 'inactive');

-- Users (password for all: user@123). restaurant_id=1 for Restaurant Staff (id 2).
INSERT INTO users (name, email, password, role, restaurant_id) VALUES
    ('Admin User', 'admin@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'admin', NULL),
    ('Restaurant Staff', 'staff@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'restaurant_staff', 1),
    ('Delivery Partner', 'delivery@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'delivery_partner', NULL),
    ('Customer User', 'customer@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'customer', NULL),
    ('DP Two', 'delivery2@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'delivery_partner', NULL),
    ('DP Three', 'delivery3@example.com', 'pbkdf2:sha256:260000$DHP2nDa6f2zSOA7l$173fec503c5241b0471c8c6c53936d5ee39d2bd5bd35b23bc13290489bd53610', 'delivery_partner', NULL);

-- Delivery partners (user_id: 3, 5, 6)
INSERT INTO delivery_partners (name, user_id, delivery_area, status) VALUES
    ('Fast Delivery Co', 3, 'North Zone', 'active'),
    ('Quick Riders', 5, 'South Zone', 'active'),
    ('City Couriers', 6, 'Central', 'inactive');

-- Menu items for restaurant 1 (The Good Bite)
INSERT INTO menu_items (restaurant_id, name, price, is_available) VALUES
    (1, 'Burger', 199.00, 1),
    (1, 'Fries', 99.00, 1),
    (1, 'Cold Drink', 49.00, 1),
    (1, 'Dessert', 149.00, 0);

-- Orders: customer 4 -> restaurant 1 (order id 1)
INSERT INTO orders (customer_id, restaurant_id, status) VALUES
    (4, 1, 'pending');

-- Order items for order 1
INSERT INTO order_items (order_id, menu_item_id, item_name, quantity, price) VALUES
    (1, 1, 'Burger', 2, 199.00),
    (1, 2, 'Fries', 1, 99.00);
