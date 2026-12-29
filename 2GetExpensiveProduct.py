def get_products(price):
    expensive=[]

    for i in price:
        if i> 100:
            expensive.append(i)
    return expensive

price=[120,45,300,85,150]

print(get_products(price))