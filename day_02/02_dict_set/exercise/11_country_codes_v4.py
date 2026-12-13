# TODO: Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "JP" : "Japan",
    "NK": "North Korea"
}

# TODO: Print the country for the given country code
# TODO: If the key is not found, print Unknown
country_code = input("Enter country code: ").upper()
print(country_codes.get(country_code, "Unknown"))

# TODO: Print all codes
for country_code in country_codes:
    print(country_code)