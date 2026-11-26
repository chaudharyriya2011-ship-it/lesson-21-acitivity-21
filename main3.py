country = {"india" : "00741",
           "USA" : "00908",
           "Nepal" : "00902",
}
print("The country code for india is: ")
print(country.get('india' , 'not found'))
print('The country code for japan is: ')
print(country.get('japan' , 'not found'))
