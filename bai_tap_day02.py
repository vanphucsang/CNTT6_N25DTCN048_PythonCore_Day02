#bài 1
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

total_revenue = 0
vip_count = 0
is_suspicious = False

max_order = orders[0]
min_order = orders[0]

for order in orders:
    total_revenue += order["price"]

    if order["price"] >= 15000000:
        vip_count += 1

    if order["price"] > max_order["price"]:
        max_order = order

    if order["price"] < min_order["price"]:
        min_order = order

    if order["price"] > 50000000:
        is_suspicious = True
        suspicious_order = order

print(f"Tong doanh thu: {total_revenue:,} VND")
print(f"So don hang VIP (>= 15tr): {vip_count} don")
print(
    f"Don hang gia tri CAO NHAT: {max_order['id']} - {max_order['name']} ({max_order['price']:,} VND)")
print(
    f"Don hang gia tri THAP NHAT: {min_order['id']} - {min_order['name']} ({min_order['price']:,} VND)")

if is_suspicious:
    print(
        f"CANH BAO RUI RO: Phat hien don {suspicious_order['id']} co gia tri {suspicious_order['price']:,} VND > 50tr!")

print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}")


#Bài 2
students = [
    {
        "id": "SV01",
        "name": " Nguyen Van An ",
        "email": " an.nguyen@rikkei.edu.vn ",
        "phone": " 0987654321 "
    },
    {
        "id": "SV02",
        "name": " Tran Thi Bich ",
        "email": " bich_gmail.com ",
        "phone": " 0912345678 "
    },
    {
        "id": "SV03",
        "name": " Le Hoang Cuong ",
        "email": " cuong@gmail.com ",
        "phone": " 09876abcde "
    },
    {
        "id": "SV04",
        "name": " Pham Minh Dung ",
        "email": " dung@gmail.com ",
        "phone": " 0355667788 "
    }
]

for student in students:
    student["name"] = student["name"].strip()
    student["email"] = student["email"].strip()
    student["phone"] = student["phone"].strip()
    email = student["email"]
    phone = student["phone"]

    if email.count("@") != 1:
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Thieu @)")
        continue

    if not (email.endswith(".com") or email.endswith(".edu.vn")):
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Sai duoi Email)")
        continue


    if not phone.isdigit():
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT chua chu)")
        continue

    if len(phone) != 10:
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong du 10 so)")
        continue

    if not phone.startswith("0"):
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong bat dau bang 0)")
        continue

    print(
        f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> HO SO HOP LE")