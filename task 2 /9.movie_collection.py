movies = {}

for i in range(1, 4):
    print("Enter details of movie", i)
    title = input("Title: ")
    director = input("Director: ")
    year = input("Release Year: ")
    rating = input("Rating: ")
    
    movies[title] = {
        "Director": director,
        "Release Year": year,
        "Rating": rating
    }

print("\nMovie Details:\n")

for title, details in movies.items():
    print("Title:", title)
    print("Director:", details["Director"])
    print("Release Year:", details["Release Year"])
    print("Rating:", details["Rating"])
    print("-------------------------")