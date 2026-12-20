
CREATE DATABASE IF NOT EXISTS blinkit_analytics;
USE blinkit_analytics;

CREATE TABLE IF NOT EXISTS clusters (
    cluster_id INT NOT NULL,
    cluster_name VARCHAR(100) DEFAULT NULL,
    city VARCHAR(50) DEFAULT NULL,
    PRIMARY KEY (cluster_id)
);

CREATE TABLE IF NOT EXISTS dark_stores (
    store_id INT NOT NULL,
    store_name VARCHAR(100) DEFAULT NULL,
    cluster_id INT DEFAULT NULL,
    pickers_on_shift INT DEFAULT NULL,
    PRIMARY KEY (store_id),
    KEY cluster_id (cluster_id),
    FOREIGN KEY (cluster_id) REFERENCES clusters(cluster_id)
);

CREATE TABLE IF NOT EXISTS categories (
    category_id INT NOT NULL,
    category_name VARCHAR(100) DEFAULT NULL,
    PRIMARY KEY (category_id)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INT NOT NULL,
    store_id INT DEFAULT NULL,
    category_id INT DEFAULT NULL,
    order_week INT DEFAULT NULL,
    order_hour INT DEFAULT NULL,
    day_part VARCHAR(30) DEFAULT NULL,
    pick_minutes INT DEFAULT NULL,
    ride_minutes INT DEFAULT NULL,
    delivery_minutes INT DEFAULT NULL,
    within_10_min INT DEFAULT NULL,
    order_value_inr INT DEFAULT NULL,
    PRIMARY KEY (order_id),
    KEY store_id (store_id),
    KEY category_id (category_id),
    FOREIGN KEY (store_id) REFERENCES dark_stores(store_id),
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);
