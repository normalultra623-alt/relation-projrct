users = [
    {'name': 'Akif', 'username': 'a456', 'password': '1234', 'blocked': False},
    {'name': 'Senan', 'username': 'sm_ov', 'password': '5423s', 'blocked': False},
    {'name': 'Kamal', 'username': 'km123', 'password': '34-kk-325', 'blocked': True}
]

# username=input("Adiniz daxil et:")
# password=input("Shifrniz daxil edin:")

# found=False

# for user in users:
#     if user["username"]==username and user["password"]==password:
#         print("Sizin hesab bloklanib")
#     else:
#         print(f"Xosh geldiniz,{user["name"]}!")
#     break

# if not found:
#     print("Username ve ya password yanlishdir!")

# password=input("Shifrniz daxil edin:")

# found=False

# for user in users:
#     if user["password"]==password and user["password"]==password:
#         print("Sizin hesab bloklanib")
#     else:
#         print(f"Xosh geldiniz,{user["name"]}!")
#     break

# if not found:
#     print("Bele bir istifadechi yoxdur")

# password=input("Shifrniz daxil edin:")

# found=False

# for user in users:
#     if user["password"]==password and user["password"]==password:
#         print("Sizin hesab bloklanib")
#     else:
#         print(f"Xosh geldiniz,{user["password"]}!")
#     break


# username = input("Username daxil et: ")
# password = input("Password daxil et: ")

# user_found = False

# for user in users:
#     if user['username'] == username:
#         user_found = True

#         if user['password'] != password:
#             print("Şifrəniz yanlışdır")
#         elif user['blocked']:
#             print("Siz bloklandinizsa daxil ola bilməzsiniz")
#         else:
#             print(f"{user['name']} giriş etdiniz")
        
#         break

# if not user_found:
#     print("Belə bir istifadəçi yoxdur")

# username = input("Username daxil et: ")
# password = input("Password daxil et: ")

# user_found = False

# for user in users:
#     if user['username'] == username:
#         user_found = True

#         if user['password'] != password:
#             print("Şifrəniz yanlışdır")
#         elif user['blocked']:
#             print("Siz bloklandinizsa daxil ola bilməzsiniz")
#         else:
#             print(f"{user['name']} giriş etdiniz")
        
#         break

# if user_found:
#     print("Filankes girish etsin")




# user = { 
#     'name': 'Elnur',
#     'height': 179,
#     'phone': {
#         'model': 'Iphone',
#     },
#     'orders': ['book', 'mouse', 'mousepad']
# }


# user=['height',179+1]
# print(user)

# user['phone']='iphone'
# user['phone']='Samsung'
# print(user)

# phone='Iphone'
# phone='Samsung'
# print("your Phone model:",phone)


# ad=('Adiniz daxil edin')

# del ad

# print('ad silindi')

# user['orders'].pop(0)
# print(user)



# user['orders'].insert(0, 'ball')

# print(user)

# user['orders'].insert(4,'headphones')
# print(user)

info=["Resul","Serifov",35]

# info=bytearray["Resul","Sefirov",35]
# print(info)

# result=bytearray.info(3)
# print(result)

shop = {
    "t-shirt": 59.00,
    "jeans": 75.00,
    "sweatshirt": 60.00, 
    "shoes": 124.99, 
    "jacket": 154.90
}

# product = input("Məhsul adını daxil edin: ")

# price = shop.get(product)

# print("Məhsul adını daxil edin:",price)

# shop["hat"] = 25.00
# shop["bag"] = 45.50
# shop["socks"] = 10.00

# print(shop)


# print(len(shop))

# for item in shop:
#     shop[item] = shop[item] * 1.3

# print(shop)