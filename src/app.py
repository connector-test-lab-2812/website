def total(items):
    return sum(i['price'] * i['count'] for i in items)
