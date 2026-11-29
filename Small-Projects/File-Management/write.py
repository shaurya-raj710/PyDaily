file = open('sampl.txt', 'w')
file.write('the content it already had is gonna get replaced')


file.close()

file2 = open('sample2', 'w')
file2.close()                            #this also works