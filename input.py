# kart="5382-1739-9201-9017"

# print("****-****-9201-9017"+kart[9:])

# print(15/4)

# num=256.91872

# rounded_after = round(num, 2)
# rounded_before = round(num, -1)


# print("Nöqtədən sonra 2-ci rəqəmə qədər:",rounded_before)
# print("Nöqtədən sonra 2-ci rəqəmə qədər:",rounded_after)

# a=15.2360099992929


# print(round(a,2))









# title = "Python Programming"

# print(title.encode())

# string = 'pythön!'

# print('The string is:', string)

# string_utf = string.encode()

# print('The encoded version is:', string_utf)

# print("bin: {0:b}, oct: {0:o}, hex: {0:x}".format(12))





# string="THIS IS GOOD"

# if string.isupper()==True:
#     print('Does not contain lowercase letter.')
# else:
#     print('Contains lowercase letter.')

# num="34"
# print(num.zfill(5))





# num = float(input("Bir float ədəd daxil edin: "))

# tam_hisse = int(num)
# reqem_sayi = len(str(abs(tam_hisse))) 

# print("Tam hissədəki rəqəmlərin sayı:", reqem_sayi)








# text="toß"
# print("Using casefold():",text.casefold())
# print("Using lowercase():",text.lower())

# eded = float(input("Bir float ədəd daxil edin: "))


# tam_hisse = int(eded) 
# reqem_sayi = len(str(abs(tam_hisse))) 
# print("Tam hissədəki rəqəmlərin sayı:", reqem_sayi)






# sentence='Men pythin seyfesideyem,bu seydefe maraqli melumatlar seyfesidir.'
# wepsite=('www.google.az')
# val=sentence.replace('seyfe','sehife')
# val=wepsite.removeprefix('www.').removesuffix('.com').upper().replace('OO','00').replace('6','5')
# print(val)



# eded = int(input("Bir ədəd daxil edin: "))

# if eded % 7 == 0 and eded % 3 == 0 and eded % 8 == 0:
#     print("Ədəd 7, 3 və 8-ə bölünür")
# else:
#     print("Ədəd eyni anda 7, 3 və 8-ə bölünmür")

# vesiqe = input("Şəxsiyyət vəsiqəsini daxil edin: ")





# if len(vesiqe) == 10:
#     ilk_hisse = vesiqe[:3]
#     son_hisse = vesiqe[3:]

#     if ilk_hisse.isalpha() and ilk_hisse.isupper() and son_hisse.isdigit():
#         print("Vəsiqə doğrudur ✅")
#     else:
#         print("Vəsiqə yanlışdır ❌")
# else:
#     print("Vəsiqə 10 simvoldan ibarət olmalıdır ❌")







# kredit = float(input("Kredit məbləğini daxil edin: "))

# if kredit < 2000:
#     print("2000 AZN-dən aşağı kredit verilmir!")
# elif kredit <= 10000:
#     faiz = 0.05
#     yekun = kredit + kredit * faiz
#     print("Yekun borc:", yekun)
# elif kredit <= 50000:
#     faiz = 0.04
#     yekun = kredit + kredit * faiz
#     print("Yekun borc:", yekun)
# elif kredit <= 200000:
#     faiz = 0.03
#     yekun = kredit + kredit * faiz
#     print("Yekun borc:", yekun)
# elif kredit <= 500000:
#     faiz = 0.02
#     yekun = kredit + kredit * faiz
#     print("Yekun borc:", yekun)
# else:
#     print("500000 AZN-dən yuxarı kredit verilmir!")






# sifre = input("Şifrəni daxil edin: ")

# if len(sifre) < 8 or len(sifre) > 40:
#     print("Şifrə 8-40 simvol arası olmalıdır!")
# elif not sifre.isascii():
#     print("Şifrə yalnız ingilis hərflərindən ibarət olmalıdır!")
# elif not sifre.isalnum():
#     print("Şifrə yalnız hərf və rəqəmlərdən ibarət olmalıdır!")
# elif not any(i.islower() for i in sifre):
#     print("Ən az 1 kiçik hərf olmalıdır!")
# elif not any(i.isupper() for i in sifre):
#     print("Ən az 1 böyük hərf olmalıdır!")
# elif not any(i.isdigit() for i in sifre):
#     print("Ən az 1 rəqəm olmalıdır!")
# elif not any(i.isalpha() for i in sifre):
#     print("Ən az 1 hərf olmalıdır!")
# else:
#     print("Şifrə doğrudur ✅")

#     nomre = input("Nömrəni daxil edin: ")
