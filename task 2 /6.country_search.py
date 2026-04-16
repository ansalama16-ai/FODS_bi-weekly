def find_country(countries, target):
    if target in countries:
        return countries.index(target)
    else:
        return "Not Found in List"

country_list = ["Nepal", "Thailand", "Vietnam", "Japan", "Korea"]

name = input("Enter country to search: ")

result = find_country(country_list, name)

print("Result:", result)