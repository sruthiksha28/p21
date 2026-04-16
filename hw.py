def square_filter(start, end):
    
    numbers = list(range(start, end + 1))

   
    squares = [n**2 for n in numbers]

   
    even_squares = [s for s in squares if s % 2 == 0]
    odd_squares = [s for s in squares if s % 2 != 0]

    print("All squares:", squares)
    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)



square_filter(1, 10)
