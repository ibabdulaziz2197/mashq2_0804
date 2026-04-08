# 1
h = input("Hujjt topshirish: ")
s = input("Suhbatdan otish: ")
t = input("Test sinovdaan otish: ")

if h == "yoq":
    print("Aval hujjat topshiring")
elif h == 'ha' and s == 'yoq':
    print("Suhbatdan otdinggizmi")
elif h == 'ha' and s == 'ha' and t == 'yoq':
    print("Test natijalari yetarli emas")
elif h == 'ha' and s == 'ha' and t == 'ha':
    print("Siz ishga qabul qilindingiz")

else:
    print("Jarayon davom etmoq da")

# 2
gap = input()

natija = ''.join(soz[0] for soz in gap.split())

print(natija)


# 3
roy = [4, 7, 2, 5, 1, 10]

natija = [son * indeks for indeks, son in enumerate(roy)]

print(natija)


# 4
soz =  ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

a = sorted(soz, key=len, reverse=True)

print("1-eng uzun soz:",  a[0])
print("2- eng uzun soz:", a[1])


# 5
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

birinchi = ""
ikinchi = ""

for soz in words:
    if len(soz) > len(birinchi):
        ikinchi = birinchi
        birinchi = soz
    elif len(soz) > len(ikinchi):
        ikinchi = soz

print("1-chi eng uzun soz:", birinchi)
print("2-chi eng uzun soz:", ikinchi)

# 6
ism = input("Ismni kiriting: ")

if len(ism) <= 2:
    natija = ism
else:
    natija = ism[0] + "X" * (len(ism) - 2) + ism[-1]

print(natija)

# 7
a = ("a", "b", "c", "d")

natija = tuple((i, el) for i, el in enumerate(a))

print(natija)

8
a = ("apple", "banana", "ok")

natija = tuple(s[::-1] for s in a)

print(natija)

# 9
d = {"a": "1", "b": "2"}

a = {value: key for key, value in d.items()}

print(a)

# 10
animals = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}

name = input("Hayvon nomini kirit: ")

if name in animals:
    print(animals[name])
else:
    print("Bunday hayvon bazada yo‘q")

# 11
def bahola(t):
    natija = []

    for ball in t:
        if ball >= 90:
            natija.append("A")
        elif 70 <= ball <= 89:
            natija.append("B")
        elif 50 <= ball <= 69:
            natija.append("C")
        else:
            natija.append("D")
        return natija

res = (95, 70, 50, 29)
print(bahola(res))

# 12
def a(ismlar):
    natija = []

    for ism in ismlar:
        uzunlik = len(ism)

        if uzunlik < 3:
            natija.append("juda qisqa")
        elif 3 <= uzunlik <= 5:
            natija.append("normal")
        else:
            natija.append("uzun")

    return natija

res = ["Ali", "Doniyor", "Jamol", "Bunyod"]
print(a(res))

# 13
func = lambda a, b: (a + b)[::-1]

print(func("salom", "dunyo"))

# 14
a = lambda m: m * 60

print(a(10))

15
a = lambda age: "ruxsat" if age >= 18 else "taqiqlanadi"

print(a(10))
print(a(18))

# 16
a = lambda url: url.endswith(".uz")

print(a("metanit.com"))


