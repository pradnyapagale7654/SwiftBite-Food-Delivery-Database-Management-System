/* =====================================================
   NORMALIZATION PROCESS
===================================================== */

/*
UN-NORMALIZED FORM (UNF)
Before normalization, all data could be stored in one table.

Order_Details
-----------------------------------------------------------------------
order_id | customer_name | phone | restaurant | item | category | price
-----------------------------------------------------------------------
1 | Rahul | 9876543210 | Dominos | Veg Pizza | Pizza | 250
1 | Rahul | 9876543210 | Dominos | Cold Coffee | Beverage | 120

Problems: Data redundancy, repeated customer/restaurant data, difficult to update.
*/

/* =====================================================
   FIRST NORMAL FORM (1NF)
===================================================== */

CREATE TABLE Order_1NF (
    order_id INT,
    customer_name VARCHAR(100),
    phone VARCHAR(15),
    restaurant VARCHAR(100),
    item VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2),
    PRIMARY KEY (order_id, item)
);

INSERT INTO Order_1NF VALUES
(1, 'Rahul Sharma', '9876543210', 'Dominos', 'Veg Pizza', 'Pizza', 250),
(1, 'Rahul Sharma', '9876543210', 'Dominos', 'Cold Coffee', 'Beverages', 120),
(2, 'Priya Patil', '9823456789', 'Burger King', 'Veg Burger', 'Burger', 150),
(3, 'Amit Joshi', '9812345678', 'Biryani House', 'Chicken Biryani', 'Biryani', 320),
(4, 'Sneha Kulkarni', '9745678901', 'Pizza Hut', 'Veg Pizza', 'Pizza', 250);

SELECT * FROM Order_1NF;

/* =====================================================
   SECOND NORMAL FORM (2NF)
===================================================== */

CREATE TABLE Customer_2NF (
    customer_id INT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE Restaurant_2NF (
    restaurant_id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE Orders_2NF (
    order_id INT PRIMARY KEY,
    customer_id INT,
    restaurant_id INT,
    FOREIGN KEY (customer_id) REFERENCES Customer_2NF(customer_id),
    FOREIGN KEY (restaurant_id) REFERENCES Restaurant_2NF(restaurant_id)
);

CREATE TABLE Order_Item_2NF (
    order_id INT,
    item VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2),
    PRIMARY KEY (order_id, item),
    FOREIGN KEY (order_id) REFERENCES Orders_2NF(order_id)
);

INSERT INTO Customer_2NF VALUES
(1, 'Rahul Sharma', '9876543210'),
(2, 'Priya Patil', '9823456789'),
(3, 'Amit Joshi', '9812345678'),
(4, 'Sneha Kulkarni', '9745678901');

INSERT INTO Restaurant_2NF VALUES
(1, 'Dominos'),
(2, 'Burger King'),
(3, 'Biryani House'),
(4, 'Pizza Hut');

INSERT INTO Orders_2NF VALUES
(1, 1, 1),
(2, 2, 2),
(3, 3, 3),
(4, 4, 4);

INSERT INTO Order_Item_2NF VALUES
(1, 'Veg Pizza', 'Pizza', 250),
(1, 'Cold Coffee', 'Beverages', 120),
(2, 'Veg Burger', 'Burger', 150),
(3, 'Chicken Biryani', 'Biryani', 320),
(4, 'Veg Pizza', 'Pizza', 250);

SELECT * FROM Customer_2NF;
SELECT * FROM Restaurant_2NF;
SELECT * FROM Orders_2NF;
SELECT * FROM Order_Item_2NF;

/* =====================================================
   THIRD NORMAL FORM (3NF DESIGN)
===================================================== */

CREATE TABLE Customer (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE Restaurant (
    restaurant_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    rating DECIMAL(2, 1),
    city VARCHAR(50)
);

CREATE TABLE Category (
    category_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50)
);

CREATE TABLE Delivery_Partner (
    partner_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    rating DECIMAL(2, 1)
);

CREATE TABLE Menu_Item (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    price DECIMAL(10, 2),
    restaurant_id INT,
    category_id INT,
    FOREIGN KEY (restaurant_id) REFERENCES Restaurant(restaurant_id),
    FOREIGN KEY (category_id) REFERENCES Category(category_id)
);

CREATE TABLE Orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    partner_id INT,
    status VARCHAR(50),
    total_amount DECIMAL(10, 2),
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (partner_id) REFERENCES Delivery_Partner(partner_id)
);

CREATE TABLE Order_Item (
    order_item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    item_id INT,
    quantity INT,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (item_id) REFERENCES Menu_Item(item_id)
);

CREATE TABLE Payment (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    amount DECIMAL(10, 2),
    method VARCHAR(50),
    status VARCHAR(50),
    FOREIGN KEY (order_id) REFERENCES Orders(order_id)
);

CREATE TABLE Review (
    review_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    restaurant_id INT,
    rating INT,
    comment TEXT,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (restaurant_id) REFERENCES Restaurant(restaurant_id)
);

/* =====================================================
   INSERT DATA (3NF)
===================================================== */

-- Customers
INSERT INTO Customer (name, email, phone) VALUES
('Rahul Sharma', 'rahul@gmail.com', '9876543210'),
('Priya Patil', 'priya@gmail.com', '9823456789'),
('Amit Joshi', 'amit@gmail.com', '9812345678'),
('Sneha Kulkarni', 'sneha@gmail.com', '9745678901'),
('Rohan Mehta', 'rohan@gmail.com', '9834567890'),
('Neha Gupta', 'neha@gmail.com', '9781234567'),
('Karan Singh', 'karan@gmail.com', '9765432109'),
('Pooja Shah', 'pooja@gmail.com', '9811122233'),
('Ankit Verma', 'ankit@gmail.com', '9871122334'),
('Simran Kaur', 'simran@gmail.com', '9866778899'),
('Aditya Deshmukh', 'adi@gmail.com', '9898989898'),
('Nisha Jain', 'nisha@gmail.com', '9871231234'),
('Vikas Yadav', 'vikas@gmail.com', '9819819819'),
('Tanvi Patil', 'tanvi@gmail.com', '9822222222'),
('Arjun Rao', 'arjun@gmail.com', '9844444444'),
('Meera Iyer', 'meera@gmail.com', '9888888888'),
('Raj Patel', 'raj@gmail.com', '9891234567'),
('Sonal Shah', 'sonal@gmail.com', '9800000000'),
('Ayesha Khan', 'ayesha@gmail.com', '9777777777'),
('Manish Kumar', 'manish@gmail.com', '9766666666');

-- Restaurants
INSERT INTO Restaurant (name, rating, city) VALUES
('Dominos', 4.3, 'Pune'),
('KFC', 4.1, 'Pune'),
('McDonalds', 4.0, 'Mumbai'),
('Burger King', 4.2, 'Delhi'),
('Pizza Hut', 4.4, 'Pune'),
('Subway', 4.0, 'Mumbai'),
('Biryani House', 4.5, 'Hyderabad'),
('Cafe Coffee Day', 4.1, 'Bangalore'),
('Barbeque Nation', 4.6, 'Pune'),
('Taco Bell', 4.2, 'Mumbai');

-- Categories
INSERT INTO Category (name) VALUES
('Pizza'), ('Burger'), ('Biryani'), ('Beverages'), ('Dessert');

-- Delivery Partners
INSERT INTO Delivery_Partner (name, rating) VALUES
('Ramesh', 4.2), ('Suresh', 4.0), ('Mahesh', 4.3), ('Ganesh', 4.1), ('Ravi', 4.4);

-- Menu Items
INSERT INTO Menu_Item (name, price, restaurant_id, category_id) VALUES
('Veg Pizza', 250, 1, 1),
('Chicken Pizza', 350, 1, 1),
('Veg Burger', 150, 4, 2),
('Chicken Burger', 220, 4, 2),
('Paneer Biryani', 280, 7, 3),
('Chicken Biryani', 320, 7, 3),
('Cold Coffee', 120, 8, 4),
('Cappuccino', 150, 8, 4),
('Ice Cream', 100, 10, 5),
('Chocolate Cake', 180, 10, 5);

-- Orders
INSERT INTO Orders (customer_id, partner_id, status, total_amount) VALUES
(1, 1, 'Delivered', 500),
(2, 2, 'Pending', 250),
(3, 3, 'Delivered', 350),
(4, 4, 'Cancelled', 200),
(5, 5, 'Delivered', 450),
(6, 1, 'Delivered', 320),
(7, 2, 'Pending', 150),
(8, 3, 'Delivered', 600),
(9, 4, 'Delivered', 280),
(10, 5, 'Cancelled', 180);

-- Order Items
INSERT INTO Order_Item (order_id, item_id, quantity) VALUES
(1, 1, 2), (1, 7, 1), (2, 3, 1), (3, 2, 1), (4, 5, 1),
(5, 6, 1), (5, 9, 2), (6, 6, 1), (7, 3, 1), (8, 1, 2),
(8, 8, 2), (9, 5, 1), (10, 9, 2);

-- Payments
INSERT INTO Payment (order_id, amount, method, status) VALUES
(1, 500, 'UPI', 'Completed'),
(2, 250, 'Cash', 'Pending'),
(3, 350, 'Card', 'Completed'),
(4, 200, 'UPI', 'Refunded'),
(5, 450, 'Card', 'Completed'),
(6, 320, 'UPI', 'Completed'),
(7, 150, 'Cash', 'Pending'),
(8, 600, 'Card', 'Completed'),
(9, 280, 'UPI', 'Completed'),
(10, 180, 'Card', 'Refunded');

-- Reviews
INSERT INTO Review (customer_id, restaurant_id, rating, comment) VALUES
(1, 1, 5, 'Best pizza in Pune!'),
(2, 4, 4, 'Good burgers, fast delivery'),
(3, 1, 4, 'Liked the crust'),
(4, 7, 5, 'Best biryani ever'),
(5, 7, 4, 'Will order again'),
(6, 7, 5, 'Amazing flavours'),
(7, 4, 3, 'Average taste'),
(8, 1, 5, 'Love the toppings'),
(9, 7, 4, 'Great portion size'),
(10, 8, 4, 'Nice ambience');

/* =====================================================
   QUERIES
===================================================== */

-- SECTION 1: BASIC SELECT
SELECT * FROM Customer;
SELECT * FROM Restaurant;
SELECT * FROM Menu_Item;
SELECT * FROM Delivery_Partner;
SELECT * FROM Orders;
SELECT * FROM Category;
SELECT * FROM Order_Item;
SELECT * FROM Payment;
SELECT * FROM Review;

-- SECTION 2: WHERE CONDITIONS
SELECT * FROM Restaurant WHERE rating > 4;
SELECT * FROM Menu_Item WHERE price < 200;
SELECT * FROM Orders WHERE status = 'Delivered';
SELECT * FROM Payment WHERE status = 'Completed';
SELECT * FROM Review WHERE rating = 5;

-- SECTION 3: ORDER BY AND LIMIT
SELECT name FROM Customer ORDER BY name;
SELECT name, price FROM Menu_Item ORDER BY price DESC;
SELECT * FROM Restaurant ORDER BY rating DESC;
SELECT * FROM Orders ORDER BY total_amount DESC;
SELECT name FROM Menu_Item ORDER BY price LIMIT 5;

-- SECTION 4: INNER JOIN
SELECT c.name, o.order_id FROM Customer c JOIN Orders o ON c.customer_id = o.customer_id;
SELECT o.order_id, p.method, p.status FROM Orders o JOIN Payment p ON o.order_id = p.order_id;
SELECT r.name AS restaurant, m.name AS item FROM Restaurant r JOIN Menu_Item m ON r.restaurant_id = m.restaurant_id;
SELECT o.order_id, dp.name AS delivery_partner FROM Orders o JOIN Delivery_Partner dp ON o.partner_id = dp.partner_id;
SELECT oi.order_id, m.name AS item, oi.quantity FROM Order_Item oi JOIN Menu_Item m ON oi.item_id = m.item_id;

-- SECTION 5: LEFT JOIN
SELECT c.name, o.order_id, o.status FROM Customer c LEFT JOIN Orders o ON c.customer_id = o.customer_id;
SELECT m.name AS item, oi.order_id FROM Menu_Item m LEFT JOIN Order_Item oi ON m.item_id = oi.item_id;
SELECT r.name AS restaurant, rv.rating, rv.comment FROM Restaurant r LEFT JOIN Review rv ON r.restaurant_id = rv.restaurant_id;
SELECT o.order_id, o.status, p.method, p.status AS payment_status FROM Orders o LEFT JOIN Payment p ON o.order_id = p.order_id;
SELECT dp.name AS partner, o.order_id, o.status FROM Delivery_Partner dp LEFT JOIN Orders o ON dp.partner_id = o.partner_id;

-- SECTION 6: GROUP BY AND HAVING
SELECT city, COUNT(*) AS total_restaurants FROM Restaurant GROUP BY city;
SELECT customer_id, COUNT(*) AS order_count FROM Orders GROUP BY customer_id;
SELECT partner_id, COUNT(*) AS deliveries FROM Orders GROUP BY partner_id;
SELECT category_id, COUNT(*) AS item_count FROM Menu_Item GROUP BY category_id;
SELECT restaurant_id, COUNT(*) AS item_count FROM Menu_Item GROUP BY restaurant_id;
SELECT restaurant_id, COUNT(review_id) AS review_count FROM Review GROUP BY restaurant_id HAVING COUNT(review_id) > 1;
SELECT customer_id, COUNT(order_id) AS order_count FROM Orders GROUP BY customer_id HAVING COUNT(order_id) > 1;

-- SECTION 7: AGGREGATE FUNCTIONS
SELECT COUNT(*) AS total_customers FROM Customer;
SELECT AVG(price) AS avg_price FROM Menu_Item;
SELECT MAX(price) AS max_price FROM Menu_Item;
SELECT MIN(price) AS min_price FROM Menu_Item;
SELECT SUM(total_amount) AS total_revenue FROM Orders;

-- SECTION 8: SUBQUERIES
SELECT name FROM Customer WHERE customer_id IN (SELECT DISTINCT customer_id FROM Orders);
SELECT name, price FROM Menu_Item WHERE price > (SELECT AVG(price) FROM Menu_Item);
SELECT name FROM Restaurant WHERE restaurant_id = (SELECT restaurant_id FROM Review GROUP BY restaurant_id ORDER BY AVG(rating) DESC LIMIT 1);
SELECT name FROM Customer WHERE customer_id NOT IN (SELECT DISTINCT customer_id FROM Orders);
SELECT name, price, category_id FROM Menu_Item WHERE price IN (SELECT MAX(price) FROM Menu_Item GROUP BY category_id);
SELECT order_id, total_amount FROM Orders WHERE total_amount > (SELECT AVG(total_amount) FROM Orders);

/* =====================================================
   VIEWS
===================================================== */

CREATE VIEW Order_Summary AS
SELECT
    o.order_id,
    c.name AS customer_name,
    dp.name AS delivery_partner,
    o.status AS order_status,
    o.total_amount,
    p.method AS payment_method,
    p.status AS payment_status
FROM Orders o
JOIN Customer c ON o.customer_id = c.customer_id
JOIN Delivery_Partner dp ON o.partner_id = dp.partner_id
LEFT JOIN Payment p ON o.order_id = p.order_id;

SELECT * FROM Order_Summary;

CREATE VIEW Restaurant_Review_Summary AS
SELECT
    r.name AS restaurant_name,
    r.city,
    COUNT(rv.review_id) AS total_reviews,
    AVG(rv.rating) AS avg_rating
FROM Restaurant r
LEFT JOIN Review rv ON r.restaurant_id = rv.restaurant_id
GROUP BY r.restaurant_id, r.name, r.city;

SELECT * FROM Restaurant_Review_Summary;

CREATE VIEW Customer_Order_History AS
SELECT
    c.name AS customer_name,
    o.order_id,
    m.name AS item_name,
    oi.quantity,
    m.price,
    (oi.quantity * m.price) AS item_total
FROM Customer c
JOIN Orders o ON c.customer_id = o.customer_id
JOIN Order_Item oi ON o.order_id = oi.order_id
JOIN Menu_Item m ON oi.item_id = m.item_id;

SELECT * FROM Customer_Order_History;

/* =====================================================
   STORED PROCEDURE
===================================================== */

DELIMITER $$

CREATE PROCEDURE PlaceOrder(
    IN p_customer_id INT,
    IN p_partner_id INT,
    IN p_item_id INT,
    IN p_quantity INT,
    IN p_amount DECIMAL(10, 2)
)
BEGIN
    INSERT INTO Orders (customer_id, partner_id, status, total_amount)
    VALUES (p_customer_id, p_partner_id, 'Pending', p_amount);

    SET @new_order_id = LAST_INSERT_ID();

    INSERT INTO Order_Item (order_id, item_id, quantity)
    VALUES (@new_order_id, p_item_id, p_quantity);
END$$

DELIMITER ;

-- Test
CALL PlaceOrder(3, 2, 5, 1, 280.00);

/* =====================================================
   TRIGGER
===================================================== */

DELIMITER $$

CREATE TRIGGER after_payment_insert
AFTER INSERT ON Payment
FOR EACH ROW
BEGIN
    IF NEW.status = 'Completed' THEN
        UPDATE Orders
        SET status = 'Confirmed'
        WHERE order_id = NEW.order_id;
    END IF;
END$$

DELIMITER ;

-- Test Trigger
INSERT INTO Payment (order_id, amount, method, status)
VALUES (7, 150, 'UPI', 'Completed');

SELECT order_id, status FROM Orders WHERE order_id = 7;