country_code = {'India' : '0091',
                'America' : '0001',
                'Russia' : '0007'}

# search dictionary for country code of India
print("Country code for India -")
print(country_code.get('India', 'Not Found'))

# search dictionary for country code of Japan
print("Country code for Japan -")
print(country_code.get('Japan', 'Not Found'))