import sys

name=sys.argv[1]
working=float(sys.argv[2])
attendence=float(sys.argv[3])

percentage=(attendence/working)*100

if(attendence>=75):
    print("attendence is satisfy")
else:
    print("attendence is not satisfy")

print("Name:",name)
print("Percentage:",percentage)