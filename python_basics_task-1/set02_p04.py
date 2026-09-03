# def add_to_cart(item, cart=[]):
#     cart.append(item)
#     return cart

# print(add_to_cart("pen"))
# print(add_to_cart("book"))
# print(add_to_cart("bag"))

# Reason :
# Since 'cart' is a mutable list, the same list object is reused in every call.
# So items appended in one call remain in the list for the next call.
def add_to_cart(item, cart=[]):
    cart=[]
    cart.append(item)
    return id(cart)

print(add_to_cart("pen"))
print(add_to_cart("book"))
print(add_to_cart("bag"))