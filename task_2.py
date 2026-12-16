MANUFACTURERS = ("NordTech", "EcoHome", "PrimeGoods", "VitaLine")

warehouse = {
    101: {
        "name": "Kettle",
        "brand": "NordTech",
        "desc": "Electric kettle 1.7L",
        "qty": 15,
        "price": 65.0,
    },
    102: {
        "name": "Toaster",
        "brand": "EcoHome",
        "desc": "Two-slot toaster",
        "qty": 10,
        "price": 45.0,
    },
    103: {
        "name": "Blender",
        "brand": "PrimeGoods",
        "desc": "Hand blender",
        "qty": 8,
        "price": 80.0,
    },
    104: {
        "name": "Lamp",
        "brand": "VitaLine",
        "desc": "Desk LED lamp",
        "qty": 12,
        "price": 35.0,
    },
}

shops = {
    "Shop_Center": {101: 5, 102: 4, 104: 3},
    "Shop_North": {102: 3, 103: 4, 104: 2},
}

receipts = []
next_receipt_id = 1


def transfer_to_shop(shop_name, sku, qty):
    if shop_name not in shops or sku not in warehouse:
        print("Invalid shop or SKU")
        return
    if qty <= 0 or warehouse[sku]["qty"] < qty:
        print("Not enough stock in warehouse")
        return
    warehouse[sku]["qty"] -= qty
    shops[shop_name][sku] = shops[shop_name].get(sku, 0) + qty


def create_receipt(shop_name, items):
    global next_receipt_id
    if shop_name not in shops:
        print("Invalid shop")
        return
    shop_stock = shops[shop_name]
    for sku, qty in items:
        if sku not in warehouse or qty <= 0 or shop_stock.get(sku, 0) < qty:
            print(f"Cannot sell SKU {sku} qty {qty} in {shop_name}")
            return
    receipt_lines = []
    total = 0.0
    for sku, qty in items:
        shop_stock[sku] -= qty
        price = warehouse[sku]["price"]
        line_sum = price * qty
        total += line_sum
        receipt_lines.append({
            "sku": sku,
            "name": warehouse[sku]["name"],
            "brand": warehouse[sku]["brand"],
            "qty": qty,
            "price": price,
            "sum": line_sum,
        })
    receipts.append({
        "id": next_receipt_id,
        "shop": shop_name,
        "lines": receipt_lines,
        "total": total,
    })
    next_receipt_id += 1


def delete_product(sku):
    if sku not in warehouse:
        print("SKU not found")
        return
    if warehouse[sku]["qty"] > 0:
        print("Cannot delete: item still in warehouse")
        return
    for s_name, s_stock in shops.items():
        if s_stock.get(sku, 0) > 0:
            print(f"Cannot delete: item still in {s_name}")
            return
    del warehouse[sku]
    for s_stock in shops.values():
        s_stock.pop(sku, None)


def search_by_brand(brand):
    for r in receipts:
        matched = [ln for ln in r["lines"] if ln["brand"] == brand]
        if matched:
            print(f"Receipt #{r['id']} ({r['shop']}): {matched}")


def search_shops_by_sku(sku):
    res = [(s_name, stock[sku]) for s_name, stock in shops.items() if stock.get(sku, 0) > 0]
    print(f"Shops with SKU {sku}: {res}")


def search_receipts_by_sku(sku):
    for r in receipts:
        if any(ln["sku"] == sku for ln in r["lines"]):
            print(r)


def receipts_over_100():
    for r in receipts:
        if r["total"] > 100:
            print(r)


def show_structures():
    print("Manufacturers:", MANUFACTURERS)
    print("Warehouse:", warehouse)
    print("Shops:", shops)
    print("Receipts:", receipts)


create_receipt("Shop_Center", [(101, 2), (102, 1)])
create_receipt("Shop_North", [(103, 1)])

while True:
    print(
        "\n1-add receipt, 2-transfer warehouse->shop, 3-delete SKU, "
        "4-search brand, 5-shops by SKU, 6-receipts by SKU, 7-total>100, 8-show all, 0-exit"
    )
    cmd = input().strip()
    if cmd == "0":
        break
    elif cmd == "1":
        s_name = input("shop: ").strip()
        cnt = int(input("lines count: ").strip())
        pairs = []
        for _ in range(cnt):
            sku = int(input("sku: ").strip())
            q = int(input("qty: ").strip())
            pairs.append((sku, q))
        create_receipt(s_name, pairs)
    elif cmd == "2":
        s_name = input("shop: ").strip()
        sku = int(input("sku: ").strip())
        q = int(input("qty: ").strip())
        transfer_to_shop(s_name, sku, q)
    elif cmd == "3":
        sku = int(input("sku: ").strip())
        delete_product(sku)
    elif cmd == "4":
        b = input("brand: ").strip()
        search_by_brand(b)
    elif cmd == "5":
        sku = int(input("sku: ").strip())
        search_shops_by_sku(sku)
    elif cmd == "6":
        sku = int(input("sku: ").strip())
        search_receipts_by_sku(sku)
    elif cmd == "7":
        receipts_over_100()
    elif cmd == "8":
        show_structures()
