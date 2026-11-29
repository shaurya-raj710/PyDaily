# we are gonna see , keyword only parameters:

def my_print(*args, sep=" ", end="\n"):

    print(args)
    print(sep.join(args))          #important
    print(sep)
    print(end)


my_print("A", "B", "C" , sep=" | ")
#note : *args ke baad defined parameters keyword-only hote hain.

#sorted is keyword only parameter

words= ["hello", "bhai", "kaiseho"]
#into decending order
sorted_words = sorted(words, key=len)
print(sorted(sorted_words, reverse=True))
# sorting in reverse


def show(a, b):
    print(a, b)

data = {"a": 10, "b": 20}

show(**data)



#very important 

def example(a, b=10, *args, **kwargs):
    print(a)
    print(b)
    print(args)
    print(kwargs)


example(5, 20, 30, 40, city="Delhi", age=21)



5
20
(30, 40)
{'city': 'Delhi', 'age': 21}