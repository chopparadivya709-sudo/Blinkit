USE blinkit_analytics;

-- C1: City performance
SELECT
    c.city,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2) AS avg_delivery_minutes
FROM orders o
JOIN dark_stores s ON o.store_id = s.store_id
JOIN clusters c ON s.cluster_id = c.cluster_id
GROUP BY c.city
ORDER BY c.city;

-- C2: Performance by hour
SELECT
    order_hour,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(within_10_min) / COUNT(*), 1) AS compliance_pct,
    ROUND(AVG(delivery_minutes), 2) AS avg_delivery_minutes
FROM orders
GROUP BY order_hour
ORDER BY order_hour;

-- C3: Cluster performance
SELECT
    c.cluster_name,
    c.city,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2) AS avg_delivery_minutes
FROM orders o
JOIN dark_stores s ON o.store_id = s.store_id
JOIN clusters c ON s.cluster_id = c.cluster_id
GROUP BY c.cluster_name, c.city
ORDER BY compliance_pct ASC;

-- C4: Category performance
SELECT
    c.category_name,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2) AS avg_delivery_minutes
FROM orders o
JOIN categories c ON o.category_id = c.category_id
GROUP BY c.category_name
ORDER BY compliance_pct ASC;

-- C5: Three bottleneck patterns
WITH cell_stats AS (
    SELECT
        c.cluster_name,
        o.day_part,
        COUNT(*) AS orders,
        ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct
    FROM orders o
    JOIN dark_stores s ON o.store_id = s.store_id
    JOIN clusters c ON s.cluster_id = c.cluster_id
    GROUP BY c.cluster_name, o.day_part
    HAVING COUNT(*) >= 100
),
ranked_cells AS (
    SELECT
        cluster_name,
        day_part,
        orders,
        compliance_pct,
        RANK() OVER (ORDER BY compliance_pct ASC) AS rnk
    FROM cell_stats
)
SELECT
    cluster_name,
    day_part,
    orders,
    compliance_pct,
    rnk
FROM ranked_cells
WHERE rnk <= 3
ORDER BY rnk;

-- C6: Worst cluster in each city
WITH cluster_stats AS (
    SELECT
        c.city,
        c.cluster_name,
        COUNT(*) AS orders,
        ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct
    FROM orders o
    JOIN dark_stores s ON o.store_id = s.store_id
    JOIN clusters c ON s.cluster_id = c.cluster_id
    GROUP BY c.city, c.cluster_name
),
ranked_clusters AS (
    SELECT
        city,
        cluster_name,
        orders,
        compliance_pct,
        RANK() OVER (
            PARTITION BY city
            ORDER BY compliance_pct ASC
        ) AS rnk
    FROM cluster_stats
)
SELECT
    city,
    cluster_name,
    orders,
    compliance_pct
FROM ranked_clusters
WHERE rnk = 1
ORDER BY city;

-- C7: Stores more than 20 percentage points below overall compliance
WITH store_stats AS (
    SELECT
        s.store_id,
        s.store_name,
        COUNT(*) AS orders,
        ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct
    FROM orders o
    JOIN dark_stores s ON o.store_id = s.store_id
    GROUP BY s.store_id, s.store_name
)
SELECT
    store_id,
    store_name,
    orders,
    compliance_pct
FROM store_stats
WHERE compliance_pct < (
    SELECT 100.0 * SUM(within_10_min) / COUNT(*) - 20
    FROM orders
)
ORDER BY compliance_pct ASC;

-- C8: Weekly trend by city
SELECT
    c.city,
    o.order_week,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1) AS compliance_pct
FROM orders o
JOIN dark_stores s ON o.store_id = s.store_id
JOIN clusters c ON s.cluster_id = c.cluster_id
GROUP BY c.city, o.order_week
ORDER BY c.city, o.order_week;

-- C9: Top three sources of late orders
SELECT
    c.cluster_name,
    o.day_part,
    COUNT(*) AS late_orders,
    SUM(o.order_value_inr) AS late_order_value_inr
FROM orders o
JOIN dark_stores s ON o.store_id = s.store_id
JOIN clusters c ON s.cluster_id = c.cluster_id
WHERE o.delivery_minutes > 10
GROUP BY c.cluster_name, o.day_part
ORDER BY late_orders DESC
LIMIT 3;

-- C9b: Total late orders
SELECT
    COUNT(*) AS total_late_orders
FROM orders
WHERE delivery_minutes > 10;

-- C10a: Total and distinct counts
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS distinct_order_id,
    COUNT(DISTINCT store_id) AS distinct_store_id,
    COUNT(DISTINCT category_id) AS distinct_category_id,
    COUNT(DISTINCT order_hour) AS distinct_order_hour,
    COUNT(DISTINCT day_part) AS distinct_day_part
FROM orders;

-- C10b: Create a composite index
CREATE INDEX idx_orders_store_hour
ON orders(store_id, order_hour);

-- C10c: Filter examples for the composite index

-- Uses the first index column
SELECT * FROM orders
WHERE store_id = 5;

-- Uses both index columns
SELECT * FROM orders
WHERE store_id = 5 AND order_hour = 19;

-- Does not efficiently use the leftmost prefix
SELECT * FROM orders
WHERE order_hour = 19;

-- D1-H2: Fresh Produce vs all other categories
-- Exclude Koramangala-HSR Afternoon

SELECT
    CASE
        WHEN c.category_name = 'Fresh Produce'
        THEN 'Fresh Produce'
        ELSE 'All other categories'
    END AS category_group,
    COUNT(*) AS total_orders,
    ROUND(AVG(o.within_10_min) * 100, 1) AS compliance_percentage
FROM orders o
JOIN categories c ON o.category_id = c.category_id
JOIN dark_stores s ON o.store_id = s.store_id
JOIN clusters cl ON s.cluster_id = cl.cluster_id
WHERE NOT (
    cl.cluster_name = 'Koramangala-HSR'
    AND o.day_part = 'Afternoon'
)
GROUP BY category_group;
