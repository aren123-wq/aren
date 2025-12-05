#1)

#1
# numbers = [5, 12, 18, 7, 25, 4, 30, 9]
# print(list(filter(lambda x: x>10,numbers)))

#2
# numbers = [5, 12, 18, 7, 25, 4, 30, 9]
# print(list(filter(lambda x: x%3==0,numbers)))

#3
# numbers = [5, 956, 333, 7, 399, 4, 30, 9]
# print(list(filter(lambda x: x>100 and x<1000,numbers)))

#4
# numbers = [5, 12, 18, 7, 25, 4, 30, 9]
# print(list(filter(lambda x: x%2==0 and x>10,numbers)))

#5
# numbers = [5, 12, 18, 7, 25, 4, 30, 9]
# def is_prime(a):
#     if a<=2:
#         return False
#     for i in range(2,int(a**0.5)+1):
#         if a % i==0:
#             return False
#     return True
# print(list(filter(is_prime,numbers)))    

#6
# numbers = [5, 113, 18, 773, 25, 4, 30, 9]
# def is_prime(a):
#     if a<=2:
#         return False
#     for i in range(2,int(a**0.5)+1):
#         if a % i==0:
#             return False
#     return True
# print(list(filter(lambda x: is_prime and x>=100 and x<1000,numbers)))
    
#2)

#1
# names = ["James","Aable","Bob","How are you"]
# print(list(filter(lambda x: x.startswith("A"),names)))

#2
# names = ["James","Aablez","Bob","How are! you?"]
# print(list(filter(lambda x: ("?") in x  or  ("!") in x,names)))

#3
# names = ["James","Aablez","Bob","How are! you"]
# print(list(filter(lambda x: len(x)%2==0,names)))

#4
# names = ["James","Aablez","Bob","How are! you?"]
# print(list(filter(lambda x: len(x)>5,names)))

#5
# names = ["James","Aablez","Bob","How are! you? "]
# print(list(filter(lambda x: x.endswith(" "),names)))

#3)
actual = [ 1 , 2 , 3 , 4 , 5 ]
expected = [ 1 , 1 , 3 , 0 , 5 ]