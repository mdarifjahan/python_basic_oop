blance = 30000

def buy_things(item, price):
    global blance
    print(f'blace before buying {item}',blance)
    blance=blance-price
    print(f'blance after buying {item}',blance)
    


buy_things('xphone' , 10000)
print(blance) 

