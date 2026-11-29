file = open('sample.txt', 'r')
content = file.read()
file.close()
print(f"Things in this files are: {content}")