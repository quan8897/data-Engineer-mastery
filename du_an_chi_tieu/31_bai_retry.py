import time
for lan in range(1, 4):
    try:
        open("kho_hang.csv")
        print("thành công!")
        break
    except Exception as e:
        print(f"Lần {lan} thất bại: {e}")
        if lan<3:
            print("chờ 1 giây")
            time.sleep(1)
