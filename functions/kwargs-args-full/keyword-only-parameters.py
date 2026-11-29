# we are gonna see , keyword only parameters:

def my_print(*args, sep=" ", end="\n"):

    print(args)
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