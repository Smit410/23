student_details={'id1':{'name':'Sara','age':6, 'grade':2},
        'id2':{'name':'rahul','age':6, 'grade':2},
        'id3':{'name':'sita','age':6, 'grade':2},
        'id4':{'name':'yesha','age':6, 'grade':2},
        'id5':{'name':'Sara','age':6, 'grade':2}}
result={}
seen_key=[]
for student_id,items in student_details.items():
    unique_key=(items['name'],items['age'],items['grade'])
    if unique_key not in seen_key:
        seen_key.append(unique_key)
        result[student_id]=items

for k,v in result.items():
    print(k,": ",v)