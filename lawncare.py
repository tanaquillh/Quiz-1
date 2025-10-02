L = int(input("What is the length of the area in feet?"))
W = int(input("What is the width of the area?"))
C = int(input("How much does your turf cost by square feet?"))

area = (L * W)
per = (L + W)
op = (per * 2)
cost = (area * C)

print("Your area would be", area)
print("The perimeter of your turf would be", op)
print("IN TOTAL YOU WILL BE SPENDING....$", cost)