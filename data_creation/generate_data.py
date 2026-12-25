import pandas as pd
from faker import Faker
faker = Faker()

def personal_data(person_type):
    if person_type == 'm':
        first_name = faker.first_name_male()
    else:
        
        first_name = faker.first_name_female()
    last_name = faker.last_name()
    dob = faker.date_of_birth(minimum_age=21)
    address = faker.address()
    ssn = faker.ssn()

    person = {'first_name':first_name,'last_name':last_name, 'dob':dob,'address':address, 'ssn':ssn, 'sex':person_type }
    return person

records=[]
for i in range(10):
    if faker.boolean():
        person = personal_data('m')
    else:
        person = personal_data('f')
    records.append(person)


df = pd.DataFrame(records)
print(df)
 
 