# returning area and circumference 
import math
def return_area_circum(radius):
    # print("Area of the circle is: ",3.14*radius*radius,"and circumference is: ",round(2*3.14*radius))
    area = round(math.pi*radius*radius,2)
    circumference = round(2*math.pi*radius,2)
    return(area,circumference)
a,c = return_area_circum(5)
print(a,c)