import time
# - - -  : Row 0
# - - -  : Row 1
# - - -  : Row 2


start_time = time.time()
for row in range(3000):
    for col in range(3000):
        print("-", end=" ")
    print()

end_time = time.time()

execution_time = end_time - start_time
print(f"Time elapsed: {execution_time} seconds")