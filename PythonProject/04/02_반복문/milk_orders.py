milk_orders = {'101': {'milk':1, 'yogurt': 5},
               '102': {'milk':2},
               '103': {'milk': 1, 'yogurt': 10},
               '104': {'yogurt': 15}}
for ho, order in milk_orders.items():
    milk = order.get('milk')
    if milk:
        print(f"{ho} 호 milk: {milk}")


