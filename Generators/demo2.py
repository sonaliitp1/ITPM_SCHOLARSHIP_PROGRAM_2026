def count_up_to(n):
    i = 1
    while i <= n:
         yield i # pause here and hand back i
         i += 1 # resume from here next time
         
gen = count_up_to(3)
print(type(gen))
print(next(gen))
print(next(gen))
print(next(gen))