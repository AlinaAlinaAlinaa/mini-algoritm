def fizzbuzz(n):
    if n < 1:
        return "Value error"
    numbers=[]
    for i in range(1,n+1):
        numbers.append(i)
    for num in range(0, len(numbers)):
        number = numbers[num]
        if number % 3==0 and number % 5==0:
            numbers[num]='FizzBuzz'
        elif number% 3==0:
            numbers[num]='Fizz'
        elif number% 5==0:
            numbers[num]='Buzz'
    return numbers
n = int(input("Введите число n: "))
print(fizzbuzz(n))


