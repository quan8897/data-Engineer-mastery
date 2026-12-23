def may_phat():
    dem=1
    print("đang nấu bát", dem)
    yield 100
    dem = dem + 1
    print("Đang nấu bát", dem)
    yield 200
    dem = dem + 1
    print("Đang nấu bát", dem)
    yield 300

hop=may_phat()
print(hop)
print(next(hop))
print(next(hop))
print(next(hop))
print(next(hop))

