# Write your reference solution here

goal = int(input())

highest =0
met =0
best =0
best_step =0
day =1
total_days =1
while True:

        steps = int(input())

        daily =""

        if steps>=goal:
                daily ="Goal met"
                met = met+1

        else:
                daily ="Goal missed"

        if steps ==(-1) or steps =="-1":
                break
        else:

                print(f"Day {day}: {steps} steps - {daily}")
                

                if steps>best_step:
                        best_step = steps
                        best = day

                day=day+1
                total_days = total_days+1

print(f"Days goal met: {met} out of {total_days-1}")
print(f"Best day: Day {best} with {best_step} steps")


        


