# x^y --> x = base, y = exponent
def generate_power(exponent):
    def power(base):
        return base ** exponent
    return power

raise_two = generate_power(2)
raise_three = generate_power(3)
raise_four = generate_power(4)

# print(raise_two(4))
# print(raise_two(5))

# print(raise_three(4))
# print(raise_three(5))

# print(raise_four(4))
# print(raise_four(5))

def create_counter():
    counter = 0
    def increment():
        nonlocal counter
        counter += 1
        return counter
    return increment

räknare_1 = create_counter()

print(räknare_1())
print(räknare_1())
print(räknare_1())
print(räknare_1())
print(räknare_1())
print(räknare_1())
print(räknare_1())
print(räknare_1())

räknare_2 = create_counter()
print(räknare_2())
