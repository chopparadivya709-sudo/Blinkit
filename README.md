# Blinkit Dark Store Operations Analytics

## Setup and reproduction

This project analyses synthetic Blinkit dark store operations using Python and MySQL.

### Tools
- Python
- MySQL
- MySQL Workbench
- Google Colab

### Project files
- generate_data.py
- load_data.sql
- schema.sql
- queries.sql
- analysis.py
- README.md

### Database
Database: blinkit_analytics

Tables:
- clusters
- dark_stores
- categories
- orders

### Data validation

| Check | Result |
|---|---:|
| Clusters | 8 |
| Dark stores | 17 |
| Categories | 6 |
| Orders | 4947 |
| Total delivery minutes | 45822 |
| Total order value (INR) | 1826582 |

### Reproduction
1. Run generate_data.py.
2. Execute schema.sql in MySQL Workbench.
3. Execute load_data.sql.
4. Execute queries.sql.
5. Run analysis.py.

### Transaction test
An update transaction was tested on store 1. The picker count changed from 3 to 4. The rollback did not restore the value, so the original value of 3 was manually restored and verified.

## Part A

All four database tables were created and checked.

| Table | Row count |
|---|---:|
| clusters | 8 |
| dark_stores | 17 |
| categories | 6 |
| orders | 4947 |

Data validation:
- Total delivery minutes: 45822
- Total order value: INR 1826582

## Part B output

### Data quality
- Total orders: 4947
- Stored day-part mismatches: 0
- Within-10-minute flag disagreements: 0
- Store with no orders: Thane East Pilot DS-17
- Total orders checked: 4947

### Overall statistics

| Metric | Result |
|---|---:|
| Compliance | 76.65% |
| Mean delivery time | 9.26 minutes |
| Standard deviation | 2.08 minutes |
| Mode delivery time | 9 minutes |
| Mean picking time | 3.86 minutes |
| Mean riding time | 5.40 minutes |

### Hour analysis

| Hour | Orders | Compliance % |
|---:|---:|---:|
| 6 | 61 | 77.05 |
| 7 | 116 | 86.21 |
| 8 | 291 | 76.98 |
| 9 | 391 | 73.91 |
| 10 | 222 | 76.58 |
| 11 | 239 | 80.33 |
| 12 | 320 | 79.69 |
| 13 | 363 | 77.69 |
| 14 | 226 | 84.07 |
| 15 | 190 | 81.58 |
| 16 | 255 | 75.29 |
| 17 | 273 | 74.73 |
| 18 | 428 | 72.90 |
| 19 | 559 | 73.17 |
| 20 | 446 | 74.66 |
| 21 | 306 | 75.82 |
| 22 | 170 | 82.94 |
| 23 | 91 | 71.43 |

Lowest qualifying hour: 18 (72.90%).
Highest qualifying hour: 7 (86.21%).

### Cluster analysis

| Cluster | Orders | Compliance % |
|---|---:|---:|
| Andheri-Bandra West | 752 | 52.53 |
| Electronic City-Bannerghatta | 439 | 79.95 |
| Indiranagar-CBD | 686 | 89.94 |
| Koramangala-HSR | 773 | 78.27 |
| Navi Mumbai | 589 | 82.85 |
| South Mumbai | 615 | 92.03 |
| Thane-Mulund | 447 | 75.17 |
| Whitefield-Marathahalli | 646 | 67.18 |

### Category analysis

| Category | Orders | Compliance % |
|---|---:|---:|
| Dairy and Eggs | 923 | 77.36 |
| Fresh Produce | 1158 | 73.14 |
| Home and Cleaning | 552 | 76.99 |
| Personal Care | 523 | 80.69 |
| Snacks and Beverages | 1012 | 78.26 |
| Staples and Grains | 779 | 75.99 |

### Day-part analysis

| Day part | Orders | Compliance % |
|---|---:|---:|
| Morning | 1081 | 76.78 |
| Afternoon | 1338 | 80.27 |
| Evening | 1961 | 73.94 |
| Late night | 567 | 77.25 |

Cluster and day-part analysis — All 32 cells
Cluster	Day part	Orders	Compliance %	Mean delivery	Std. dev.
Andheri-Bandra West	Afternoon	205	81.95	9.12	1.68
Andheri-Bandra West	Evening	294	9.18	13.04	1.83
Andheri-Bandra West	Late night	87	79.31	9.14	1.72
Andheri-Bandra West	Morning	166	78.92	9.00	1.77
Electronic City-Bannerghatta	Afternoon	125	76.00	9.34	1.63
Electronic City-Bannerghatta	Evening	181	81.77	9.10	1.58
Electronic City-Bannerghatta	Late night	54	79.63	9.24	1.43
Electronic City-Bannerghatta	Morning	79	82.28	9.22	1.65
Indiranagar-CBD	Afternoon	177	90.96	8.55	1.62
Indiranagar-CBD	Evening	271	89.67	8.45	1.66
Indiranagar-CBD	Late night	82	84.15	8.61	1.77
Indiranagar-CBD	Morning	156	92.31	8.29	1.54
Koramangala-HSR	Afternoon	214	59.81	9.99	2.58
Koramangala-HSR	Evening	293	83.62	8.78	1.73
Koramangala-HSR	Late night	94	85.11	8.94	1.43
Koramangala-HSR	Morning	172	88.37	8.79	1.53
Navi Mumbai	Afternoon	158	80.38	9.17	1.61
Navi Mumbai	Evening	238	82.77	8.96	1.60
Navi Mumbai	Late night	71	85.92	8.72	1.65
Navi Mumbai	Morning	122	84.43	9.07	1.50
South Mumbai	Afternoon	174	94.83	8.10	1.60
South Mumbai	Evening	260	91.92	8.26	1.59
South Mumbai	Late night	56	91.07	8.45	1.55
South Mumbai	Morning	125	88.80	8.46	1.71
Thane-Mulund	Afternoon	111	82.88	8.98	1.67
Thane-Mulund	Evening	177	85.31	8.90	1.61
Thane-Mulund	Late night	49	10.20	12.08	1.64
Thane-Mulund	Morning	110	80.00	9.11	1.60
Whitefield-Marathahalli	Afternoon	174	79.31	9.22	1.63
Whitefield-Marathahalli	Evening	247	80.97	9.26	1.57
Whitefield-Marathahalli	Late night	74	81.08	9.09	1.47
Whitefield-Marathahalli	Morning	151	23.84	11.90	2.22
Qualifying cells (100 or more orders): 23

Three lowest-compliance qualifying cells:
1. Andheri-Bandra West — Evening: 294 orders, 9.18% compliance, 267 late orders.
2. Whitefield-Marathahalli — Morning: 151 orders, 23.84% compliance, 115 late orders.
3. Koramangala-HSR — Afternoon: 214 orders, 59.81% compliance, 86 late orders.
Lowest-compliance excluded cell: Thane-Mulund — Late night, 49 orders, 10.20% compliance.

Bottleneck stage and category analysis
Overall averages: Picking = 3.86 minutes; riding = 5.40 minutes.
Pattern	Mean pick	Pick excess	Mean ride	Ride excess	Slow stage
Andheri-Bandra West — Evening	7.59	3.73	5.45	0.05	Picking
Whitefield-Marathahalli — Morning	3.58	-0.28	8.32	2.92	Riding
Koramangala-HSR — Afternoon	4.83	0.97	5.16	-0.25	Picking
Category breakdown — Andheri-Bandra West, Evening
Category	Orders	Compliance %	Gap vs category
Fresh Produce	71	9.86	-0.68
Home and Cleaning	36	13.89	-4.71
Staples and Grains	44	9.09	0.09
Dairy and Eggs	46	6.52	2.66
Personal Care	36	11.11	-1.93
Snacks and Beverages	61	6.56	2.63
Category-driven: No.

Category breakdown — Whitefield-Marathahalli, Morning
Category	Orders	Compliance %	Gap vs category
Fresh Produce	37	29.73	-5.89
Dairy and Eggs	34	20.59	3.25
Snacks and Beverages	34	20.59	3.25
Category-driven: No.

Category breakdown — Koramangala-HSR, Afternoon
Category	Orders	Compliance %	Gap vs category
Personal Care	20	95.00	-35.19
Home and Cleaning	25	76.00	-16.19
Snacks and Beverages	42	88.10	-28.28
Fresh Produce	71	8.45	51.36
Dairy and Eggs	32	90.62	-30.81
Staples and Grains	24	75.00	-15.19
Category-driven: Yes. Fresh Produce mean picking time = 7.52 minutes; other orders = 3.49 minutes.

### Three bottleneck patterns

| Rank | Cluster | Day part | Orders | Compliance % | Late orders |
|---:|---|---|---:|---:|---:|
| 1 | Andheri-Bandra West | Evening | 294 | 9.18 | 267 |
| 2 | Whitefield-Marathahalli | Morning | 151 | 23.84 | 115 |
| 3 | Koramangala-HSR | Afternoon | 214 | 59.81 | 86 |

There were 23 qualifying cluster/day-part cells with at least 100 orders.

The lowest-compliance excluded cell was Thane-Mulund Late night, with 49 orders and 10.20% compliance.

### Python and SQL reconciliation

| Pattern | Python orders | SQL orders | Python compliance | SQL compliance | Python late | SQL late | Match |
|---|---:|---:|---:|---:|---:|---:|---|
| Andheri-Bandra West Evening | 294 | 294 | 9.18 | 9.2 | 267 | 267 | Yes |
| Whitefield-Marathahalli Morning | 151 | 151 | 23.84 | 23.8 | 115 | 115 | Yes |
| Koramangala-HSR Afternoon | 214 | 214 | 59.81 | 59.8 | 86 | 86 | Yes |

### Stage and category findings

Overall mean picking time was 3.86 minutes and mean riding time was 5.40 minutes.

| Pattern | Pick mean | Pick excess | Ride mean | Ride excess | Stage |
|---|---:|---:|---:|---:|---|
| Andheri-Bandra West Evening | 7.59 | 3.73 | 5.45 | 0.05 | Picking |
| Whitefield-Marathahalli Morning | 3.58 | -0.28 | 8.32 | 2.92 | Riding |
| Koramangala-HSR Afternoon | 4.83 | 0.97 | 5.16 | -0.25 | Picking |

Koramangala-HSR Afternoon was category-driven. Fresh Produce compliance was 8.45%, with a gap of 51.36 percentage points against the cell compliance.

Fresh Produce mean picking time in this pattern was 7.52 minutes, compared with 3.49 minutes for other orders.

### Weekly trend

| City | Weeks 1-2 orders | Weeks 1-2 compliance | Weeks 7-8 orders | Weeks 7-8 compliance |
|---|---:|---:|---:|---:|
| Bengaluru | 562 | 84.88 | 698 | 72.64 |
| Mumbai | 574 | 80.84 | 639 | 66.67 |

Outside the three patterns:
- Bengaluru compliance fell from 89.05% to 77.97%.
- Mumbai compliance fell from 87.70% to 77.51%.


Weekly performance — Early vs late weeks
City	Period	Orders	Compliance %
Bengaluru	Weeks 1–2	562	84.88
Bengaluru	Weeks 7–8	698	72.64
Bengaluru outside patterns	Weeks 1–2	475	89.05
Bengaluru outside patterns	Weeks 7–8	590	77.97
Mumbai	Weeks 1–2	574	80.84
Mumbai	Weeks 7–8	639	66.67
Mumbai outside patterns	Weeks 1–2	512	87.70
Mumbai outside patterns	Weeks 7–8	547	77.51
Compliance falls:
- Bengaluru: All orders fell by 12.24 percentage points. Outside the three patterns, compliance fell by 11.09 points. Only 1.15 points disappear.
- Mumbai: All orders fell by 14.17 percentage points. Outside the three patterns, compliance fell by 10.18 points. 3.99 points disappear.
  
## Part C

### C1 — City results

| City | Orders | Compliance % | Average delivery |
|---|---:|---:|---:|
| Bengaluru | 2544 | 78.9 | 9.15 |
| Mumbai | 2403 | 74.3 | 9.39 |

### C2 — Hour results

| Order hour | Orders | Compliance % | Average delivery |
|---:|---:|---:|---:|
| 6 | 61 | 77.0 | 8.95 |
| 7 | 116 | 86.2 | 8.84 |
| 8 | 291 | 77.0 | 9.27 |
| 9 | 391 | 73.9 | 9.32 |
| 10 | 222 | 76.6 | 9.35 |
| 11 | 239 | 80.3 | 9.03 |
| 12 | 320 | 79.7 | 9.09 |
| 13 | 363 | 77.7 | 9.08 |
| 14 | 226 | 84.1 | 9.05 |
| 15 | 190 | 81.6 | 9.14 |
| 16 | 255 | 75.3 | 9.45 |
| 17 | 273 | 74.7 | 9.49 |
| 18 | 428 | 72.9 | 9.41 |
| 19 | 559 | 73.2 | 9.43 |
| 20 | 446 | 74.7 | 9.39 |
| 21 | 306 | 75.8 | 9.23 |
| 22 | 170 | 82.9 | 8.99 |
| 23 | 91 | 71.4 | 9.30 |

SQL and Python results matched. Among hours with at least 100 orders, hour 18 had the lowest compliance (72.9%) and hour 7 had the highest (86.2%).
:::
:::writing{variant="standard" id="62842"}
### C3 — Cluster results

| Cluster | City | Orders | Compliance % | Average delivery |
|---|---|---:|---:|---:|
| Andheri-Bandra West | Mumbai | 752 | 52.5 | 10.63 |
| Whitefield-Marathahalli | Bengaluru | 646 | 67.2 | 9.85 |
| Thane-Mulund | Mumbai | 447 | 75.2 | 9.32 |
| Koramangala-HSR | Bengaluru | 773 | 78.3 | 9.13 |
| Electronic City-Bannerghatta | Bengaluru | 439 | 80.0 | 9.21 |
| Navi Mumbai | Mumbai | 589 | 82.9 | 9.01 |
| Indiranagar-CBD | Bengaluru | 686 | 89.9 | 8.46 |
| South Mumbai | Mumbai | 615 | 92.0 | 8.27 |

SQL and Python results matched for all eight clusters.
:::
### C4 — Category results

| Category | Orders | Compliance % | Average delivery |
|---|---:|---:|---:|
| Fresh Produce | 1158 | 73.1 | 9.41 |
| Staples and Grains | 779 | 76.0 | 9.31 |
| Home and Cleaning | 552 | 77.0 | 9.36 |
| Dairy and Eggs | 923 | 77.4 | 9.24 |
| Snacks and Beverages | 1012 | 78.3 | 9.11 |
| Personal Care | 523 | 80.7 | 9.10 |

### C5 — Bottleneck patterns

### C5 — Bottleneck patterns

| Rank | Cluster | Day part | Orders | Compliance % |
|---:|---|---|---:|---:|
| 1 | Andheri-Bandra West | Evening | 294 | 9.2 |
| 2 | Whitefield-Marathahalli | Morning | 151 | 23.8 |
| 3 | Koramangala-HSR | Afternoon | 214 | 59.8 |

The query uses two CTEs. The first calculates cluster and day-part compliance and filters cells using HAVING COUNT(*) >= 100. The second ranks qualifying cells using RANK() OVER (ORDER BY compliance ascending).
### C6 — Worst cluster in each city

| City | Cluster | Orders | Compliance % |
|---|---|---:|---:|
| Bengaluru | Whitefield-Marathahalli | 646 | 67.2 |
| Mumbai | Andheri-Bandra West | 752 | 52.5 |

### C7 — Stores below overall compliance by more than 20 percentage points

| Store ID | Store | Orders | Compliance % |
|---:|---|---:|---:|
| 1 | Andheri West DS-1 | 339 | 52.2 |
| 2 | Bandra West DS-2 | 413 | 52.8 |

### C8 — Weekly compliance

| City | Week | Orders | Compliance % |
|---|---:|---:|---:|
| Bengaluru | 1 | 273 | 85.0 |
| Bengaluru | 2 | 289 | 84.8 |
| Bengaluru | 3 | 296 | 83.1 |
| Bengaluru | 4 | 302 | 78.5 |
| Bengaluru | 5 | 339 | 80.2 |
| Bengaluru | 6 | 347 | 77.2 |
| Bengaluru | 7 | 343 | 72.6 |
| Bengaluru | 8 | 355 | 72.7 |
| Mumbai | 1 | 287 | 83.6 |
| Mumbai | 2 | 287 | 78.0 |
| Mumbai | 3 | 297 | 75.8 |
| Mumbai | 4 | 308 | 75.6 |
| Mumbai | 5 | 288 | 74.7 |
| Mumbai | 6 | 297 | 74.7 |
| Mumbai | 7 | 317 | 62.8 |
| Mumbai | 8 | 322 | 70.5 |

### C9 — Late orders

| Cluster | Day part | Late orders | Late order value (INR) |
|---|---|---:|---:|
| Andheri-Bandra West | Evening | 267 | 100062 |
| Whitefield-Marathahalli | Morning | 115 | 39178 |
| Koramangala-HSR | Afternoon | 86 | 28377 |

Total late orders: 1155.
**C9b — Total late orders across the entire orders table:** 1,155.

### C10 — Index analysis

| Column | Distinct values | Selectivity |
|---|---:|---:|
| order_id | 4947 | 1.0000 |
| store_id | 16 | 0.0032 |
| category_id | 6 | 0.0012 |
| order_hour | 18 | 0.0036 |
| day_part | 4 | 0.0008 |

Composite index created: idx_orders_store_hour on (store_id, order_hour).

| Key name | Sequence | Column |
|---|---:|---|
| idx_orders_store_hour | 1 | store_id |
| idx_orders_store_hour | 2 | order_hour |

Index interpretation:
1. WHERE store_id = 5 can use the index.
2. WHERE store_id = 5 AND order_hour = 19 can use both columns.
3. WHERE order_hour = 19 alone generally cannot use the composite index efficiently because order_hour is not the leftmost column.

## D1 — Diagnosis

## D1 — Diagnosis

### 1. Bottleneck pattern table

| Rank | Cluster | City | Day part | Orders | Compliance % | Late orders | Share of all late orders % | Slow stage | Category-driven |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 1 | Andheri-Bandra West | Mumbai | Evening | 294 | 9.18 | 267 | 23.12 | Picking | No |
| 2 | Whitefield-Marathahalli | Bengaluru | Morning | 151 | 23.84 | 115 | 9.96 | Riding | No |
| 3 | Koramangala-HSR | Bengaluru | Afternoon | 214 | 59.81 | 86 | 7.45 | Picking | Yes |

### 2. Hypothesis tests

**H1 — Each bottleneck has one dominant slow stage**

- **Hypothesis:** Each of the three bottleneck patterns has either picking or riding as its dominant slow stage.
- **Test:** Compare each pattern's mean picking and riding time against the corresponding all-order averages.
- **Numbers:** Andheri evening: picking excess 3.73 minutes, riding excess 0.05. Whitefield morning: picking excess -0.28, riding excess 2.92. Koramangala afternoon: picking excess 0.97, riding excess -0.25.
- **Verdict:** Confirmed. Each pattern has exactly one stage with an excess of at least 0.5 minutes.

**H2 — Fresh Produce is slower in every cluster**

- **Hypothesis:** Fresh Produce has lower compliance than all other categories outside Koramangala-HSR Afternoon.
- **Test:** Compare Fresh Produce orders against all other category orders outside Koramangala-HSR Afternoon.
- **Numbers:** Fresh Produce: 1,087 orders, 77.4% compliance. Other categories: 3,646 orders, 77.4% compliance. Difference: 0.0 percentage points.
- **Verdict:** Rejected. Fresh Produce does not have lower overall compliance in this comparison.

**H3 — The three bottleneck patterns explain the weekly compliance decline**

- **Hypothesis:** Removing the three bottleneck patterns will largely eliminate the decline from weeks 1–2 to weeks 7–8.
- **Test:** Compare early and late compliance for all orders and for orders outside the three patterns in both cities.
- **Numbers:** Bengaluru fell 12.24 percentage points overall and 11.09 points outside the patterns. Mumbai fell 14.17 points overall and approximately 10.18 points outside the patterns.
- **Verdict:** Rejected. A substantial decline remains outside the three patterns in both cities.

### 3. Diagnosis summary

The three bottleneck patterns contain 659 orders, representing 13.32% of all 4,947 orders, and account for 468 late orders, or 40.52% of all 1,155 late orders. Andheri-Bandra West Evening is the most severe problem, with 9.18% compliance and picking as its slow stage. Whitefield-Marathahalli Morning has 23.84% compliance and a riding bottleneck. Koramangala-HSR Afternoon has 59.81% compliance, a picking bottleneck and a strong Fresh Produce issue: its 71 Fresh Produce orders have only 8.45% compliance. The three patterns are important, but the weekly decline outside them shows that broader operational issues also need attention.

## D2 — Dashboard specification

# Regional Ops Review

The dashboard contains exactly four sheets for reviewing weekly performance, hourly compliance, cluster bottlenecks and sources of late orders.

### Sheet 1 — Weekly compliance by city

**Chart type:** Line chart

**Data source:** C8

**Fields:**
- Dimension: order_week
- Dimension / line colour: city
- Measure: compliance_pct

**Axes:**
- X-axis: Order week (1–8)
- Y-axis: Compliance percentage
- One separate line for Bengaluru and Mumbai.

**Data displayed:**

| City | Week | Orders | Compliance % |
|---|---:|---:|---:|
| Bengaluru | 1 | 273 | 85.0 |
| Bengaluru | 2 | 289 | 84.8 |
| Bengaluru | 3 | 296 | 83.1 |
| Bengaluru | 4 | 302 | 78.5 |
| Bengaluru | 5 | 339 | 80.2 |
| Bengaluru | 6 | 347 | 77.2 |
| Bengaluru | 7 | 343 | 72.6 |
| Bengaluru | 8 | 355 | 72.7 |
| Mumbai | 1 | 287 | 83.6 |
| Mumbai | 2 | 287 | 78.0 |
| Mumbai | 3 | 297 | 75.8 |
| Mumbai | 4 | 308 | 75.6 |
| Mumbai | 5 | 288 | 74.7 |
| Mumbai | 6 | 297 | 74.7 |
| Mumbai | 7 | 317 | 62.8 |
| Mumbai | 8 | 322 | 70.5 |

**Interpretation:** Bengaluru compliance declines from 85.0% in week 1 to 72.7% in week 8. Mumbai declines from 83.6% to 70.5%, with a particularly low result in week 7.

### Sheet 2 — Compliance by hour

**Chart type:** Bar chart

**Data source:** C2

**Fields:**
- Dimension: order_hour
- Measures: compliance_pct, orders

**Axes:**
- X-axis: Order hour
- Y-axis: Compliance percentage
- Bar height: Compliance percentage
- Display order count as a data label.

**Data displayed:**

| Hour | Orders | Compliance % |
|---:|---:|---:|
| 6 | 61 | 77.0 |
| 7 | 116 | 86.2 |
| 8 | 291 | 77.0 |
| 9 | 391 | 73.9 |
| 10 | 222 | 76.6 |
| 11 | 239 | 80.3 |
| 12 | 320 | 79.7 |
| 13 | 363 | 77.7 |
| 14 | 226 | 84.1 |
| 15 | 190 | 81.6 |
| 16 | 255 | 75.3 |
| 17 | 273 | 74.7 |
| 18 | 428 | 72.9 |
| 19 | 559 | 73.2 |
| 20 | 446 | 74.7 |
| 21 | 306 | 75.8 |
| 22 | 170 | 82.9 |
| 23 | 91 | 71.4 |

**Interpretation:** Hour 18 has the lowest compliance among hours with at least 100 orders (72.9%). Hour 7 has the highest (86.2%). Hour 19 has the largest order volume, with 559 orders.

### Sheet 3 — Cluster by day-part heat map

**Chart type:** Heat map

**Data source:** All 32 Part B cluster/day-part cells.

**Fields:**
- Rows: cluster_name
- Columns: day_part
- Colour intensity: compliance percentage
- Cell label: order count and compliance percentage.

Cells with fewer than 100 orders must be marked as low-volume cells and interpreted cautiously.

**Data displayed:**

| Cluster | Day part | Orders | Compliance % |
|---|---|---:|---:|
| Andheri-Bandra West | Afternoon | 205 | 81.95 |
| Andheri-Bandra West | Evening | 294 | 9.18 |
| Andheri-Bandra West | Late night | 87 | 79.31 |
| Andheri-Bandra West | Morning | 166 | 78.92 |
| Electronic City-Bannerghatta | Afternoon | 125 | 76.00 |
| Electronic City-Bannerghatta | Evening | 181 | 81.77 |
| Electronic City-Bannerghatta | Late night | 54 | 79.63 |
| Electronic City-Bannerghatta | Morning | 79 | 82.28 |
| Indiranagar-CBD | Afternoon | 177 | 90.96 |
| Indiranagar-CBD | Evening | 271 | 89.67 |
| Indiranagar-CBD | Late night | 82 | 84.15 |
| Indiranagar-CBD | Morning | 156 | 92.31 |
| Koramangala-HSR | Afternoon | 214 | 59.81 |
| Koramangala-HSR | Evening | 293 | 83.62 |
| Koramangala-HSR | Late night | 94 | 85.11 |
| Koramangala-HSR | Morning | 172 | 88.37 |
| Navi Mumbai | Afternoon | 158 | 80.38 |
| Navi Mumbai | Evening | 238 | 82.77 |
| Navi Mumbai | Late night | 71 | 85.92 |
| Navi Mumbai | Morning | 122 | 84.43 |
| South Mumbai | Afternoon | 174 | 94.83 |
| South Mumbai | Evening | 260 | 91.92 |
| South Mumbai | Late night | 56 | 91.07 |
| South Mumbai | Morning | 125 | 88.80 |
| Thane-Mulund | Afternoon | 111 | 82.88 |
| Thane-Mulund | Evening | 177 | 85.31 |
| Thane-Mulund | Late night | 49 | 10.20 |
| Thane-Mulund | Morning | 110 | 80.00 |
| Whitefield-Marathahalli | Afternoon | 174 | 79.31 |
| Whitefield-Marathahalli | Evening | 247 | 80.97 |
| Whitefield-Marathahalli | Late night | 74 | 81.08 |
| Whitefield-Marathahalli | Morning | 151 | 23.84 |

**Interpretation:** Andheri-Bandra West Evening has the lowest compliance among qualifying cells at 9.18%. Whitefield-Marathahalli Morning is next at 23.84%, followed by Koramangala-HSR Afternoon at 59.81%. Low-volume cells are marked separately.

### Sheet 4 — Where late orders come from

**Chart type:** Pie chart

**Data source:** C9 and C9b.

**Fields:**
- Dimension: bottleneck pattern or all other cells
- Measure: late_orders
- Segment size: number of late orders
- Label: percentage share of all late orders.

**Pie chart segments:**

| Segment | Late orders | Share of all late orders % |
|---|---:|---:|
| Andheri-Bandra West — Evening | 267 | 23.12 |
| Whitefield-Marathahalli — Morning | 115 | 9.96 |
| Koramangala-HSR — Afternoon | 86 | 7.45 |
| All other cells | 687 | 59.48 |
| **Total** | **1155** | **100.00 approximately** |

**Interpretation:** The three bottleneck patterns contribute 468 late orders, or 40.52% of all late orders. Andheri-Bandra West Evening alone contributes 267 late orders, making it the largest individual bottleneck segment.

**Dashboard conclusion:** Regional operations should prioritise the three identified bottleneck patterns while continuing to monitor broader weekly and hourly compliance trends.

## D3 — Prioritised fixes

The target compliance baseline (B) is the compliance of all orders outside the three bottleneck patterns.

- Total orders: 4,947
- Orders in the three patterns: 659
- Orders outside the patterns: 4,288
- Late orders outside the patterns: 687
- Compliant orders outside the patterns: 3,601
- Target baseline B = (3,601 / 4,288) × 100 = 83.98%

Expected recovered orders are calculated using:

Expected gain = Pattern orders × (Target compliance − Current compliance) / 100.

### Prioritised improvement plan

| Priority | Target cell | Evidence: stage/category findings | Concrete action | Target and expected gain | Effort and reason | Risk | Success verification |
|---:|---|---|---|---|---|---|---|
| 1 | Andheri-Bandra West — Evening | 9.18% compliance; picking excess 3.73 minutes; not category-driven. | Increase evening picker coverage, balance picker workload, pre-stage frequently ordered products and improve shelf slotting. | Target 83.98%; gain = 294 × (83.98 − 9.18) / 100 = approximately 220 recovered orders. | High — requires staffing changes and store-process improvements. | Higher staffing costs may not be justified if evening order demand decreases. | Re-run the cluster/day-part analysis and monitor evening compliance, picking time and late orders. |
| 2 | Whitefield-Marathahalli — Morning | 23.84% compliance; riding excess 2.92 minutes; not category-driven. | Increase morning rider availability, improve dispatch staging, balance rider assignments and review delivery routes. | Target 83.98%; gain = 151 × (83.98 − 23.84) / 100 = approximately 91 recovered orders. | Medium — requires rider scheduling and dispatch coordination. | Additional rider capacity may remain underused outside peak morning demand. | Re-run the cluster/day-part analysis and monitor morning riding time, compliance and late orders. |
| 3 | Koramangala-HSR — Afternoon | 59.81% compliance; picking excess 0.97 minutes; category-driven by Fresh Produce. Fresh Produce compliance is 8.45%, with mean picking time of 7.52 minutes versus 3.49 minutes for other orders. | Create a dedicated Fresh Produce picking zone, improve produce shelf organisation, pre-stage frequently ordered items and review picking procedures. | Target 83.98%; gain = 214 × (83.98 − 59.81) / 100 = approximately 52 recovered orders. | Medium — requires category-specific layout and process changes. | Pre-staging produce may affect freshness if inventory is not managed properly. | Re-run the cluster/day-part and category analysis; monitor Fresh Produce picking time, compliance and late orders. |

### Expected impact

The three improvements could recover approximately 363 orders within the analysis period:

- Priority 1: approximately 220 orders.
- Priority 2: approximately 91 orders.
- Priority 3: approximately 52 orders.

These are estimates based on bringing each target cell to the 83.98% outside-pattern baseline, not guaranteed results. Actual improvement should be checked using the same Python analysis and SQL queries after the operational changes.
:::
