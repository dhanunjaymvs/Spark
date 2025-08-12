import pandas

student_dict = {
                "student" : ["Angela", "James","Lily"] ,
                 "score" : [56,76,98]
}


# print(student_dict)

# for (key,value ) in student_dict.items():
#     print(key,value)

student_df = pandas.DataFrame(student_dict)
# print(student_df)

# for (key,value) in student_df.items():
#     print(key,value)

for (index,row ) in student_df.iterrows():
    print(row.student, row.score)