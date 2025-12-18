import requests

response = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")
print(f"Response status: {response.status_code}")

data = response.json()
print("Availble keys in the response: ")
print(list(data.keys()))

# Look at some interesting data
print(f"\nName: {data['name']}")
print(f"ID: {data['id']}")
print(f"Height: {data['height']}")
print(f"Weight: {data['weight']}")

print(f"\nTypes:")
for type_info in data["types"]:
    print(f"  - {type_info["type"]["name"]}")

print(f"\nStats:")
for stat in data["stats"]:
    stat_name = stat["stat"]["name"]
    stat_value = stat["base_stat"]
    print(f"  {stat_name}: {stat_value}")

print(f"\nAbilities:")
for ability in data["abilities"]:
    print(f"  - {ability["ability"]["name"]}")

# Sprite (image URL)
print(f"\nSprite URL: {data['sprites']['front_default']}")
