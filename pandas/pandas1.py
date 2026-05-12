import pandas as pd

#Dataset created by me for the demo practice
mydataSet = {
    "Name" : ["Subham","Swahan","Abinash","Gaurav","Shidharth"],
    "Roll" : [85,214,15,186,189],
    "Maths" : [90,80,83,52,88],
    "Physics" : [94,83,75,63,91],
    "Chemistry" :[89,82,70,44,90]
}

results = pd.DataFrame(mydataSet)
print(results)


# Storing the result to the output result csv file .. 
# we use results.to_csv("path") for storing the dataframe in csv format 
# we can use reuslts.to_excel("path",index = False) for excel format (.xlsx style)
# index false means starting from 1 rather than 0 


results.to_csv("results.csv", index=False)