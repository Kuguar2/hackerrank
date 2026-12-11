"""

PROBLEM: 

We are given n points on a plane. Our task is to find a triangle with the smallest and biggest area.
However the triangles cannot be degenerate

EXAMPLE: 

Sample Input 

5
-68 -100
91 -46
-48 -50
-91 81
-10 -62
Sample Output 

910.0 15010.5

"""

def find_min_max_triangle_area() -> None:
    n = int(input())

    points = [list(map(int, input().strip().split())) for _ in range(n)]
    areas = []

    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                xA,yA = points[i]
                xB,yB = points[j]
                xC,yC = points[k]

                #calculating vectors
                v1_x = xB - xA
                v1_y = yB - yA
                v2_x = xC - xA
                v2_y = yC - yA

                # Decided to use vector cross product instead of Heron's formula to avoid square roots and float precision errors
                area = abs(v1_x*v2_y - v1_y*v2_x)/2 
                
                if(area > 0):
                    areas.append(area)

    print(min(areas), max(areas))  

if __name__ == "__main__":
    find_min_max_triangle_area()