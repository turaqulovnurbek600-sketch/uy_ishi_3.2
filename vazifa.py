# x = int(input("x = ")) #1 masala
# yigindi = 0
# for i in range(1, x + 1):
#     print(i, end=" ")
#     yigindi += i
# print(f"\nYig'indi: {yigindi}")

# x = int(input("x = ")) #2 masala
# boshlanish = x if x % 2 == 0 else x - 1
# for i in range(boshlanish, 1, -2):
#     print(i, end=" ")


# son = int(input("son = "))#3 masala
# for raqam in str(abs(son)):
#     print(raqam, end=" ")

# x = int(input("x = ")) #4 masala
# for i in range(x, 0, -1):
#     if i % 2 == 0:
#         print(i, end=" ")

# for son in range(10, 100):#5 masala
#     tub = True
#     for boluvchi in range(2, int(son ** 0.5) + 1):
#         if son % boluvchi == 0:
#             tub = False
#             break
#     if tub:
#         print(son, end=" ")

# son = int(input("son = "))#6 masala
# son = abs(son)
# if son == 0:
#     print(0)
# else:
#     while son > 0:
#         print(son % 10, end=" ")
#         son //= 10
