from generate_data import build_dataset
data = build_dataset()

# --------------------------------------------------
# 1. DAY PARTS
# --------------------------------------------------

def day_part(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 15:
        return "Afternoon"
    elif 16 <= hour <= 20:
        return "Evening"
    else:
        return "Late night"


print("\nTASK 1: DAY PARTS")

test_hours = [6, 10, 11, 15, 16, 20, 21, 23]

for hour in test_hours:
    print("Hour {}: {}".format(hour, day_part(hour)))

day_part_mismatches = 0

for order in data["orders"]:
    if order["day_part"] != day_part(order["order_hour"]):
        day_part_mismatches += 1

print("Stored day-part mismatches:", day_part_mismatches)


# --------------------------------------------------
# 2. LOOK-UPS AND STORE WITH NO ORDERS
# --------------------------------------------------

print("\nTASK 2: LOOK-UPS AND STORES")

cluster_lookup = {}

for cluster in data["clusters"]:
    cluster_lookup[cluster["cluster_id"]] = (
        cluster["cluster_name"],
        cluster["city"]
    )

store_lookup = {}

for store in data["dark_stores"]:
    cluster_name, city = cluster_lookup[store["cluster_id"]]

    store_lookup[store["store_id"]] = (
        store["store_name"],
        cluster_name,
        city
    )

category_lookup = {}

for category in data["categories"]:
    category_lookup[category["category_id"]] = category["category_name"]

stores_with_orders = set()

for order in data["orders"]:
    stores_with_orders.add(order["store_id"])

print("Stores with no orders:")

for store_id, details in store_lookup.items():
    if store_id not in stores_with_orders:
        print(store_id, details)

print("Total orders loaded:", len(data["orders"]))


# --------------------------------------------------
# 3. REUSABLE STATISTICS FUNCTION
# --------------------------------------------------

def segment_stats(rows):
    n = len(rows)

    if n == 0:
        return (0, 0, 0, 0, 0)

    compliant = 0
    delivery_sum = 0
    delivery_counts = {}

    for order in rows:
        delivery = order["delivery_minutes"]
        delivery_sum += delivery

        if delivery <= 10:
            compliant += 1

        if delivery not in delivery_counts:
            delivery_counts[delivery] = 0

        delivery_counts[delivery] += 1

    compliance_pct = compliant * 100 / n
    mean_delivery = delivery_sum / n

    squared_difference_sum = 0

    for order in rows:
        difference = order["delivery_minutes"] - mean_delivery
        squared_difference_sum += difference ** 2

    std_dev = (squared_difference_sum / n) ** 0.5

    mode = min(
        delivery_counts,
        key=lambda value: (-delivery_counts[value], value)
    )

    return (
        n,
        compliance_pct,
        mean_delivery,
        std_dev,
        mode
    )


orders = data["orders"]

print("\nTASK 3: ALL-ORDER STATISTICS")
print(segment_stats(orders))

flag_disagreements = 0

for order in orders:
    calculated_flag = 1 if order["delivery_minutes"] <= 10 else 0

    if calculated_flag != order["within_10_min"]:
        flag_disagreements += 1

print("Compliance flag disagreements:", flag_disagreements)


# --------------------------------------------------
# 4. SEGMENT TABLES
# --------------------------------------------------

def group_orders(rows, key_function):
    groups = {}

    for order in rows:
        key = key_function(order)

        if key not in groups:
            groups[key] = []

        groups[key].append(order)

    return groups


def print_segment_table(title, groups):
    print("\n" + title)
    print("{:<30} {:>8} {:>13} {:>13} {:>13} {:>8}".format(
        "Segment", "Orders", "Compliance", "Mean delivery",
        "Std dev", "Mode"
    ))

    for segment in sorted(groups, key=str):
        stats = segment_stats(groups[segment])

        print("{:<30} {:>8} {:>12.2f}% {:>13.2f} {:>13.2f} {:>8}".format(
            str(segment),
            stats[0],
            stats[1],
            stats[2],
            stats[3],
            stats[4]
        ))


hour_groups = group_orders(
    orders, lambda order: order["order_hour"]
)

cluster_groups = group_orders(
    orders,
    lambda order: store_lookup[order["store_id"]][1]
)

category_groups = group_orders(
    orders,
    lambda order: category_lookup[order["category_id"]]
)

day_part_groups = group_orders(
    orders, lambda order: order["day_part"]
)

print("\nTASK 4: SEGMENT TABLES")

print_segment_table("BY HOUR", hour_groups)
print_segment_table("BY CLUSTER", cluster_groups)
print_segment_table("BY CATEGORY", category_groups)
print_segment_table("BY DAY PART", day_part_groups)

eligible_hours = []

for hour, rows in hour_groups.items():
    if len(rows) >= 100:
        eligible_hours.append((hour, segment_stats(rows)[1]))

lowest_hour = min(eligible_hours, key=lambda item: item[1])
highest_hour = max(eligible_hours, key=lambda item: item[1])

print("\nHours with at least 100 orders:")
print("Lowest compliance hour:", lowest_hour)
print("Highest compliance hour:", highest_hour)


# --------------------------------------------------
# 5. CELLS AND THREE BOTTLENECK PATTERNS
# --------------------------------------------------

cell_groups = group_orders(
    orders,
    lambda order: (
        store_lookup[order["store_id"]][1],
        order["day_part"]
    )
)

print("\nTASK 5: ALL 32 CLUSTER-DAY-PART CELLS")

print("{:<30} {:<15} {:>8} {:>13} {:>13} {:>10}".format(
    "Cluster", "Day part", "Orders", "Compliance",
    "Mean delivery", "Std dev"
))

for cell in sorted(cell_groups):
    stats = segment_stats(cell_groups[cell])

    print("{:<30} {:<15} {:>8} {:>12.2f}% {:>13.2f} {:>10.2f}".format(
        cell[0], cell[1], stats[0], stats[1], stats[2], stats[3]
    ))

qualifying_cells = []

for cell, rows in cell_groups.items():
    if len(rows) >= 100:
        qualifying_cells.append(cell)

print("\nQualifying cells (at least 100 orders):",
      len(qualifying_cells))

remaining_cells = qualifying_cells.copy()
bottleneck_patterns = []

for rank in range(1, 4):
    worst_cell = min(
        remaining_cells,
        key=lambda cell: segment_stats(cell_groups[cell])[1]
    )

    bottleneck_patterns.append(worst_cell)
    remaining_cells.remove(worst_cell)

    rows = cell_groups[worst_cell]
    stats = segment_stats(rows)

    late_orders = 0

    for order in rows:
        if order["delivery_minutes"] > 10:
            late_orders += 1

    print(
        "Rank {}: {} | {} | Orders: {} | Compliance: {:.2f}% | "
        "Late orders: {}".format(
            rank, worst_cell[0], worst_cell[1],
            stats[0], stats[1], late_orders
        )
    )

non_qualifying_cells = []

for cell, rows in cell_groups.items():
    if len(rows) < 100:
        non_qualifying_cells.append(cell)

if non_qualifying_cells:
    worst_excluded = min(
        non_qualifying_cells,
        key=lambda cell: segment_stats(cell_groups[cell])[1]
    )

    excluded_stats = segment_stats(cell_groups[worst_excluded])

    print("\nLowest-compliance excluded cell:",
          worst_excluded)
    print("Orders:", excluded_stats[0])
    print("Compliance: {:.2f}%".format(excluded_stats[1]))


# --------------------------------------------------
# 6. SQL RECONCILIATION
# The matching SQL figures are added to README.
# --------------------------------------------------

print("\nTASK 6: SQL RECONCILIATION")
print("Use the three patterns above to compare with SQL C5 and C9.")
print("The Python order and late-order counts must match SQL.")
print("The compliance percentages must differ by no more than 0.1 points.")


# --------------------------------------------------
# 7. SLOW STAGE AND CATEGORY RESPONSIBILITY
# --------------------------------------------------

all_stats = segment_stats(orders)

all_pick_mean = sum(
    order["pick_minutes"] for order in orders
) / len(orders)

all_ride_mean = sum(
    order["ride_minutes"] for order in orders
) / len(orders)

print("\nTASK 7: STAGE AND CATEGORY ANALYSIS")

print("All-order mean picking time:", round(all_pick_mean, 2))
print("All-order mean riding time:", round(all_ride_mean, 2))

for cell in bottleneck_patterns:
    rows = cell_groups[cell]

    cell_pick_mean = sum(
        order["pick_minutes"] for order in rows
    ) / len(rows)

    cell_ride_mean = sum(
        order["ride_minutes"] for order in rows
    ) / len(rows)

    pick_excess = cell_pick_mean - all_pick_mean
    ride_excess = cell_ride_mean - all_ride_mean

    if pick_excess >= 0.5 and pick_excess > ride_excess:
        stage = "picking"
    elif ride_excess >= 0.5 and ride_excess > pick_excess:
        stage = "riding"
    else:
        stage = "neither"

    print("\nCell:", cell)
    print("Orders:", len(rows))
    print("Mean picking time:", round(cell_pick_mean, 2))
    print("Picking excess:", round(pick_excess, 2))
    print("Mean riding time:", round(cell_ride_mean, 2))
    print("Riding excess:", round(ride_excess, 2))
    print("Slow stage:", stage)

    cell_compliance = segment_stats(rows)[1]
    category_cell_groups = group_orders(
        rows,
        lambda order: category_lookup[order["category_id"]]
    )

    category_driven = False
    category_details = []

    print("Categories with at least 20 orders:")

    for category_name, category_rows in category_cell_groups.items():
        if len(category_rows) >= 20:
            category_compliance = segment_stats(category_rows)[1]
            gap = cell_compliance - category_compliance

            print(
                "{} | Orders: {} | Compliance: {:.2f}% | Gap: {:.2f} points".format(
                    category_name,
                    len(category_rows),
                    category_compliance,
                    gap
                )
            )

            if gap >= 20:
                category_driven = True
                category_details.append((category_name, category_rows))

    print("Category-driven:", "yes" if category_driven else "no")

    for category_name, category_rows in category_details:
        other_rows = []

        for order in rows:
            if category_lookup[order["category_id"]] != category_name:
                other_rows.append(order)

        category_pick_mean = sum(
            order["pick_minutes"] for order in category_rows
        ) / len(category_rows)

        if other_rows:
            other_pick_mean = sum(
                order["pick_minutes"] for order in other_rows
            ) / len(other_rows)
        else:
            other_pick_mean = 0

        print(
            "{} mean picking: {:.2f} | Other orders mean picking: {:.2f}".format(
                category_name, category_pick_mean, other_pick_mean
            )
        )


# --------------------------------------------------
# 8. WEEKLY COMPLIANCE DECLINE BY CITY
# --------------------------------------------------

print("\nTASK 8: WEEKLY DECLINE BY CITY")

cities = sorted(set(
    details[2] for details in store_lookup.values()
))

bottleneck_set = set(bottleneck_patterns)


def city_week_stats(city, weeks, outside_patterns):
    selected = []

    for order in orders:
        order_city = store_lookup[order["store_id"]][2]
        cell = (
            store_lookup[order["store_id"]][1],
            order["day_part"]
        )

        if order_city == city and order["order_week"] in weeks:
            if not outside_patterns or cell not in bottleneck_set:
                selected.append(order)

    if not selected:
        return (0, 0)

    compliant = 0

    for order in selected:
        if order["delivery_minutes"] <= 10:
            compliant += 1

    return (len(selected), compliant * 100 / len(selected))


for city in cities:
    print("\nCITY:", city)

    all_early = city_week_stats(city, [1, 2], False)
    all_late = city_week_stats(city, [7, 8], False)

    outside_early = city_week_stats(city, [1, 2], True)
    outside_late = city_week_stats(city, [7, 8], True)

    all_fall = all_early[1] - all_late[1]
    outside_fall = outside_early[1] - outside_late[1]

    fall_disappears = all_fall - outside_fall

    print("ALL ORDERS, weeks 1-2: {} orders, {:.2f}% compliance".format(
        all_early[0], all_early[1]
    ))
    print("ALL ORDERS, weeks 7-8: {} orders, {:.2f}% compliance".format(
        all_late[0], all_late[1]
    ))
    print("All-orders fall: {:.2f} percentage points".format(all_fall))

    print("OUTSIDE PATTERNS, weeks 1-2: {} orders, {:.2f}% compliance".format(
        outside_early[0], outside_early[1]
    ))
    print("OUTSIDE PATTERNS, weeks 7-8: {} orders, {:.2f}% compliance".format(
        outside_late[0], outside_late[1]
    ))
    print("Outside-pattern fall: {:.2f} percentage points".format(
        outside_fall
    ))

    print("Fall that disappears: {:.2f} percentage points".format(
        fall_disappears
    ))

print("\nPART B ANALYSIS COMPLETED")
