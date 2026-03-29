#import json
#p_json = '{"name": "Kolawole", "age": 25, "skills": ["python", "java"]}'
#object1 = ['dare','samuel','benjamin']
#print(type(p))
#print(type(object1))
#with open('data.json','w') as f:
# json.dump(object1, f)


#import pickle
#data = [1,2,3,4,5]
#p = pickle.dumps(data)
#original = pickle.loads(p)
#print(original)

import json
with open('data.json', 'r') as p:
    data = json.load(p)

print(type(data))

import pickle
pickle_convert = pickle.dumps(data)
print(type(pickle_convert))
print(pickle_convert)

