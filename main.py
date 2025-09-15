def all_sub_sets(sets):  
    n = len(sets) 
    result = [] 

    for i in range(0, n+1): 
        for j in range(0, i): 
            result.append(sets[j:i]) 

    return result 

str = input("Enter a string: ") 
print(all_sub_sets(str))
