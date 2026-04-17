# find even and odd number and square them seperatly
even_list = []
odd_list = []

def even_odd():
    for i in range(1, 100):
        if i % 2 == 0:
            even_list.append(i)
        else:
            odd_list.append(i)
even_odd()

sq_even_lst = []
sq_odd_lst = []

def square_even_list(lst):
    for i in lst:
        squared = i**2
        sq_even_lst.append(squared)

def square_odd_list(lst):
    for i in lst:
        squared = i**2
        sq_odd_lst.append(squared)

print(sq_even_lst)
print(sq_odd_lst)