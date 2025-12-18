import requests

def get_pokemon(pokemon_name):
    """Fetch pokemon data from pokeapi"""
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower()}"

    try: 
        response = requests.get(url)

        if response.status_code == 404:
            return None # Pokemon not found
        elif response.status_code != 200:
            print(f"Error: API returned status {response.status_code}")
            return None
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

def display_pokemon_data(data):
    """Display Pokemon information in a nice format"""

    #Header 
    name = data["name"].capitalize()
    pokemon_id = data["id"]
    print(f"\n{'='*60}")
    print(f"  {name} (#{pokemon_id})")
    print(f"{'='*60}")

    #Basic Info
    height = data["height"]/10 
    weight = data["weight"]/10 
    print(f"\n📏 Height: {height}m")
    print(f"⚖️  Weight: {weight}kg")

    #Types
    print(f"\n🏷️  Type(s):")
    for type_info in data["types"]:
        type_name = type_info["type"]["name"].capitalize()
        print(f"  - {type_name}")
    
    #Stats
    print(f"\n📊 Base Stats:")
    for stat in data["stats"]:
        stat_name = stat["stat"]["name"].replace("-", " ")
        stat_value = stat["base_stat"]
        #Create a simple bar chart
        bar = "█" * (stat_value//10)
        print(f"  {stat_name:15} {stat_value:3} {bar}")

    #Abilities
    print(f"\n💪 Abilities:")
    for ability in data["abilities"]:
        ability_name = ability["ability"]["name"].replace("-", " ")
        is_hidden = " (Hidden)" if ability["is_hidden"] else ""
        print(f"  - {ability_name}{is_hidden}")

    #Sprite
    sprite_url = data["sprites"]["front_default"]
    print(f"\n🖼️  Sprite: {sprite_url}")
    print(f"{'='*60}\n")

def main():
    print("*** Pokemon Info CLI ***")
    print("="*60)

    while True:
        try:
            choice = int(input(f"What would you like to do?\n1: Search for a Pokemon\n2: Exit\n"))
            if choice == 1:
                pokemon_name = input("\nEnter Pokemon name or ID: ")
                print(f"\nFetching {pokemon_name}...")
                data = get_pokemon(pokemon_name)

                if data:
                    display_pokemon_data(data)  
                else:
                    print(f"✗ Pokemon '{pokemon_name}' not found. Try another one!")              
                continue

            elif choice == 2:
                print("Thank you for using Pokemon API CLI")
                break

            else:
                print("Invalid choice, try again")

        except ValueError:
            print("Input not valid")

main()

    