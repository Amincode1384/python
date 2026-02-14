orders = [
    {"id": 1, "price": 120000, "status": "paid"},
    {"id": 2, "price": 80000, "status": "pending"},
    {"id": 3, "price": 200000, "status": "paid"},
    {"id": 4, "price": 50000, "status": "canceled"},
]
total_paid_amount = 0
status_account={}

for order in orders:
    status = order.get("status","unknown")
    if status in status_account:
        status_account[status]+=1
    else:
        status_account[status]=1

    if status=="paid":
        price= order.get("price")
        if isinstance(price,(int,float)):
            total_paid_amount+=price

            
print(f"total paid amount: {total_paid_amount}")
print(f"order status count: {status_account}")