import requests
who = input("what pokemon would you like??? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+who).json()
# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
print("name:", pokemon["name"])
print("ability:", pokemon["abilities"][0]["ability"]["name"])
print("Id:", pokemon["id"])
print("hight:", pokemon["height"])
print("weight:",  pokemon["weight"])





