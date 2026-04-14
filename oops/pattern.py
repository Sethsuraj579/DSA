def pattern(pattern_type):
    # Example implementation, replace with your own logic
    n= int(input("Enter the pattern size: "))
    if pattern_type == "star":
        print("*" * n)
    elif pattern_type == "triangle":
        for i in range(1, n + 1):
            print(" " * (n - i), "*" * (2 * i - 1))
    elif pattern_type == "diamond":
        for i in range(1, n + 1):
            print(" " * (n - i) + "*" * (2 * i - 1))
        for i in range(n - 1, 0, -1):
            print(" " * (n - i) + "*" * (2 * i - 1))
    elif pattern_type == "quit":
        print("Exiting...")
    else:
        print("Unknown pattern type.")

pattern_type = ""
while pattern_type != "quit":
    pattern_type = input("Enter the type of pattern (e.g., 'star', 'triangle','Diamond', 'quit' to exit): ").strip().lower()
    pattern(pattern_type)
