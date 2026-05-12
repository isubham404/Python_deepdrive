import pandas as pd

a = [1,2,3,4]
Var = pd.Series(a,index=["w","x","y","z"]) #This makes the index as w,x,y,z rather than 0,1,2,3

print(Var)

#printing specific index
print(Var["x"])

#printing a range 

print(Var["w":"y"]) #It will print w,x,y index 

#Key value pair series 
calories = {"Egg":200 , "Rice" : 258 , "Roti":200}

calData = pd.Series(calories)
print(calData)

#if we have multiple series in a data set we use then DataFrame 
data = {
    'Name' : ['Subham','Shree','jay'] #These are the data in column Name
    ,'Age' : [19,20,22]

}

dataS = pd.DataFrame(data)
print(dataS)