import time

i  = 0

while i < 100:
    i += 1
    time.sleep(0.5)
    print(f"\r {i}%", end="")