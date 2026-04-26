# 1 way of creating thedict
# sub = { "english" : 34 , "maths": 45, "hindi" : 56, "kannada" : 67}
# print(sub)


# # 2 way of creating the dict
# subject =  dict()
# subject['math'] = 66
# subject["kannada"]= 44
# subject["physics"] = 33

# print (subject)


# 3 way of creating the dict 
name = ['maths' , 'kannada' , 'biology'] # here in key place we can give as something els also 
score= [3,4,5]# here in key place we can give as something els also 

subjects = dict(zip(name, score))
print(subjects)


for i,j in subjects.items():
    print(f"{i} : {j}") 

