test_input = """Hammer,ZoneA,100,50
Drill,ZoneB,20,10
Saw,ZoneA,30,15
Nails,ZoneC,200,300
Screws,ZoneB,10,10
Corrupt,Line,Error
Paint,ZoneC,40,5
"""

with open("warehouse_stock.txt", "w") as f:
    f.write(test_input)

def audit_inventory(filename):
    with open(filename, "r") as file:
        zones = {}
        low_stock_items = []
        for line in file:
            if not line.strip(): continue
            l = line.strip().split(",")
            if len(l) != 4:
                continue
            product = l[0]
            zone = l[1]
            try:
                shelfqty = int(l[2])
                backroomqty = int(l[3])
            except ValueError:
                continue
            total_stock = shelfqty + backroomqty
            if zone in zones:
                zones[zone] += total_stock
            else:
                zones[zone] = total_stock
            if total_stock < 50:
                low_stock_items.append((product, total_stock))
        return zones, low_stock_items

       
def generate_reorder_list(zone_totals, low_stock_items):
            with open("inventory_report.txt", "w") as f:
                f.write("ZONE INVENTORY COUNTS\n")
                f.write("---------------------\n")
                for zone, total in zone_totals.items():
                     f.write(f"{zone}: {total}\n")
                f.write("\nREORDER ALERTS (< 50 items)\n")
                f.write("---------------------------\n")
                for product, stock in low_stock_items:
                     f.write(f"{product} ({stock} items)\n") 
def main():
    zone_totals, low_stock_list = audit_inventory("warehouse_stock.txt")
    print(f"Zone Totals: {zone_totals}")
    print(f"Low Stock Items: {low_stock_list}")
    generate_reorder_list(zone_totals, low_stock_list)
main()
