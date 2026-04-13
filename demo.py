# function to calculate area of a circle
def area_of_circle(radius):
    pi = 3.14159
    area = pi * (radius ** 2)
    return area

# function to calculate area of a triangle
def area_of_triangle(base, height):
    area = (base * height) / 2
    return area

# Test cases
if __name__ == "__main__":
    # Test area_of_circle
    assert area_of_circle(0) == 0.0
    assert abs(area_of_circle(1) - 3.14159) < 0.00001
    assert abs(area_of_circle(2) - 12.56636) < 0.00001
    print("All tests for area_of_circle passed!")

    # Test area_of_triangle
    assert area_of_triangle(0, 10) == 0.0
    assert area_of_triangle(5, 10) == 25.0
    assert area_of_triangle(3, 4) == 6.0
    print("All tests for area_of_triangle passed!")

