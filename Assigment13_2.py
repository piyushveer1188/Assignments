def Area(radius,PI=3.14):
    result = None
    result = PI*radius*radius
    return result
def main():
   radius = int(input("Enter the radius : "))
   ans=Area(radius)
   print("Area of circle:",ans)

if __name__ == "__main__":
    main()