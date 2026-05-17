import datetime

now=datetime.datetime.now()

print(now)

print(now.year)  # kuvab praeguse aasta
print(now.month) #kuvab praeguse kuu
print(now.day)   # kuvab praeguse päeva
print(now.hour)  # kuvab praeguse kellaaja

weekday = now.strftime("%A")
print(weekday)
