import time

i = 0

while i < 100:
    i += 1
    print(f"\r {i}%", end="")
    time.sleep(0.5)