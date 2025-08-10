from geometry_pkg.area import circle_area,rectangle_area
from geometry_pkg.preimeter import circle_perimeter, rectangle_perimeter

print("Gemoetry Calculations")
print("choose an option 1. Area of Circle 2. Area of Rectangle 3. Perimeter of Circle 4. Perimeter of Rectangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    radius = float(input("Enter the radius of the circle: "))
    area = circle_area(radius)
    print(f"The area of the circle with radius {radius} is {area}")
elif choice == 2:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = retangle_area(length, width)
    print(f"The area of the rectangle with length {length} and width {width} is {area}")
elif choice == 3:
    radius = float(input("Enter the radius of the circle: "))
    perimeter = circle_perimeter(radius)
    print(f"The perimeter of the circle with radius {radius} is {perimeter}")
elif choice == 4:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    perimeter = rectangle_perimeter(length, width)
    print(f"The perimeter of the rectangle with length {length} and width {width} is {perimeter}")
else:
    print("Invalid choice. Please select a valid option.")