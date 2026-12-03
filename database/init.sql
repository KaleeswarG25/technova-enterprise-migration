USE technova;

CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    status VARCHAR(30) DEFAULT 'PLACED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT IGNORE INTO customers (id, name, email, phone) VALUES
(1, 'Arun Kumar', 'arun@technova.com', '9876543210'),
(2, 'Priya Sharma', 'priya@technova.com', '9876543211'),
(3, 'Rahul Verma', 'rahul@technova.com', '9876543212'),
(4, 'Divya Raj', 'divya@technova.com', '9876543213'),
(5, 'Karthik S', 'karthik@technova.com', '9876543214');

INSERT IGNORE INTO products (id, name, price, stock) VALUES
(1, 'Laptop', 65000.00, 50),
(2, 'Smartphone', 25000.00, 100),
(3, 'Keyboard', 1500.00, 200),
(4, 'Monitor', 12000.00, 75),
(5, 'Headphones', 3000.00, 150);
