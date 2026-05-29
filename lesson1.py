# a=2
# b=10
# c=3
# d=12
# e=5

# f=2+(10*3-12)**5
# print(f)




# a=84523716
# b=3
# c=a/b

# print(c)







# print('l don\'t need "capuccino" or something else')

# print("l don\'t need \"capuccino\" or something else")

# word="Python"
# print("z" in word)





# a='ha'
# b=200
# c=a*b
# print(c)





# evezlik = 'Men '
# isim = "Python "
# feil = "oyrenirem"

# print(evezlik+isim+feil)





# a=6
# b=3
# c=6//3
# print(c)

# --------------------------------------
# ----------------------------------------

# string=str(input())

# print(string)

# string_default=input()

# print(string_default)

# ---------------------------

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

# str ="Oglandunyasi"

# if str.isidentifier() == True:
#   print(' https://www.',str,".az ")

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

# if not nomre.startswith("+994"):
#     print("Nömrə +994 ilə başlamalıdır!")
# elif len(nomre) != 13:
#     print("Nömrə 13 simvoldan ibarət olmalıdır!")
# elif not nomre[1:].isdigit():
#     print("+ işarəsindən sonra yalnız rəqəmlər olmalıdır!")
# else:
#     print("Nömrə düzgündür ✅")

#     metn = input("Metni daxil edin: ")
# kohne = input("Dəyişmək istədiyin sözü daxil et: ")
# yeni = input("Nəyə dəyişmək istədiyini daxil et: ")

# netice = metn.replace(kohne, yeni)

# print("Nəticə:", netice)

# ----------------------------------

# while True:
#     password = input("Şifrəni daxil edin: ")

#     errors = []

    
#     if len(password) < 8 or len(password) > 40:
#         errors.append("Şifrə 8-40 simvol aralığında olmalıdır!")

    
#     if not password.isalnum():
#         errors.append("Şifrə yalnız hərf və rəqəmlərdən ibarət olmalıdır!")

 
#     has_upper = False
#     has_lower = False

#     for char in password:
#         if char.isupper():
#             has_upper = True
#         if char.islower():
#             has_lower = True

#     if not has_upper:
#         errors.append("Ən az bir böyük hərf olmalıdır!")

#     if not has_lower:
#         errors.append("Ən az bir kiçik hərf olmalıdır!")

    
#     has_letter = False
#     has_digit = False

#     for char in password:
#         if char.isalpha():
#             has_letter = True
#         if char.isdigit():
#             has_digit = True

#     if not has_letter:
#         errors.append("Ən az bir hərf olmalıdır!")

#     if not has_digit:
#         errors.append("Ən az bir rəqəm olmalıdır!")

   
#     if len(errors) == 0:
#         print("Şifrə düzgündür ✅")
#         break
#     else:
#         for err in errors:
#             print(err)
#         print("Yenidən cəhd edin!\n")






# while True:
#     number = input("Nömrəni daxil edin: ")

#     errors = []

#     if not number.startswith("+994"):
#         errors.append("Nömrə +994 ilə başlamalıdır!")

#     if len(number) != 13:
#         errors.append("Nömrə 13 simvoldan ibarət olmalıdır!")

#     if number[0] != "+" or not number[1:].isdigit():
#         errors.append("Nömrə '+' işarəsindən sonra yalnız rəqəmlərdən ibarət olmalıdır!")

#     if len(errors) == 0:
#         print("Nömrə düzgündür ✅")
#         break
#     else:
#         for err in errors:
#             print(err)
#         print("Yenidən cəhd edin!\n")




# --------------------------


# result=0
# for item in range(1,101):
#     result+=item
#     print(result)

# for item in range(100_000,1,-1):
#     if item%9999==0:
#         print(item)
#         break




# message='Men her gun Python oyrenirem'
# string="aıoueəiöü"

# result=''

# for herf in message:
#     if herf not in string: 
#         result+=herf
#         print(result)




# message = input("Cümlə daxil edin: ")

# saitler = "aeəiıoöuüAEƏIİOÖUÜ"
# i = 0

# for herf in message:
#     if herf in saitler:
#         i += 1

# print("Hecaların sayı:", i)

 
# cumle = "Men her gun Python oyrenirem"
# saitler = "aeiouəıöüAEIOUƏIÖÜ"

# netice = ""

# for herf in cumle:
#     if herf not in saitler:
#         netice += herf

# ters = ""
# for i in range(len(netice)-1, -1, -1):
#     ters += netice[i]

# print(ters)
# -------------




# my_string='Programiz'
# my_char='r'

# print(my_string.count(my_char))

# l = [1, 3, 4, 0]
# print(any(l)).__bool__

# l=[0,False]
# print(any(l)).__delattr__

# l=[0,False,5]
# print(any(l)).__getattribute__

# l=[]
# print(any(l)).__hash__


# male="Oghlan"

# if print(input(male)):
#     ("gede bilersen:")
# else:
#     print("artiq gede bilmez")



# string='cat'
# width=5

# for item in string:
#     if string.ljust(width):
#         item

# print(item) 


# string='cat'
# width=5

# for item in string:
#     if string.ljust(width):
#         item==string

# print(item) 


# string='cat'
# width=5

# for item in string:
#     if item==string.ljust(width):
#         item+=-4

# print(item) 

# string="ZEVS ARE AWESOME"

# for value in string:
#     if(string.lower()):
#         print("The strings are same")
#     else:
#         print("The strings are not same")



# string="ISREAL and PALESTINE LIVE PEACE"

# for item in string:
#     if(string.lower()):
#         print("Maybe Israil stop killing childs")
#     elif("Israil fight hamas like man and get peace with palestine"):    
#         if(string.count()):
#             if("Or war is still going in gaza"):
#                 print(item)




# text="Kimano only Dressing Boys and Mans sporters"
# message_text=text.replace('Ma','Mr').lower()
# print(message_text)

# text='Rooster is Singing'

# number=25


# result=''

# for animal in text:
#     result=text.replace('Roo','Raa').replace('Si','So')
#     number*=2
#     print(result,number)

# import re

# def titlecase(s):
#     return re.sub(r"[A-Za-z]+('[A-Za-z]+)?",
#     lambda mo:mo.group(0)[0].upper()+
#     mo.group(0)[1:].lower(),
#     s)

# text="He's an enginner,isn,t he?"
# print(titlecase(text))

# number = "-290"
# print(number.zfill(8))

# number = "+290"
# print(number.zfill(8))

# text = "--random+text"
# print(text.zfill(20))



