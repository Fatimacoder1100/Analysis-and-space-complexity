#process of recursion

#function 
def prints(n):
    if n <= 0:
        return
    print("Codingal")
    prints(n // 2)
    prints(n // 2)

#input from user enter a number for n value
number = int(input("Enter a number of your choice : "))

prints(number)