# Write your solution here

# creating recipes list
def file_to_list(recipes_file):
    recipes_list = []
    with open(recipes_file) as new_file:
        recipe = []
        for row in new_file:
            if row == "\n":
                recipes_list.append(recipe)
                recipe = []
                continue
            recipe.append(row.strip())
        if recipe:
            recipes_list.append(recipe)
    return recipes_list



# search for recipes based in the names of the recipe
def search_by_name(filename: str, word: str):
    recipes_list = file_to_list(filename)
    found_recipes = []
    for recipe in recipes_list:
        if word.lower() in recipe[0].lower():
            found_recipes.append(recipe[0])
    return found_recipes


#search for recipes based on the preparation
def search_by_time(filename: str, prep_time: int):
    recipes_list = file_to_list(filename)
    found_recipes = []
    for recipe in recipes_list:
        if prep_time >= int(recipe[1]):
            recipe_name = recipe[0]
            recipe_time = f"preparation time {recipe[1]} min"
            joint_string = f"{recipe_name}, {recipe_time}"
            found_recipes.append(joint_string)
    return found_recipes

# search for recipes based on the ingredients
def search_by_ingredient(filename: str, ingredient: str):
    recipes_list = file_to_list(filename)
    found_recipes = []
    for recipe in recipes_list:
        if ingredient in recipe[2:]:
            recipe_name = recipe[0]
            recipe_time = f"preparation time {recipe[1]} min"
            joint_string = f"{recipe_name}, {recipe_time}"
            found_recipes.append(joint_string)
    return found_recipes


if __name__ == "__main__":
    found_recipes = search_by_name("recipes1.txt", "cake")
    for recipe in found_recipes:
       print(recipe)

    found_recipes = search_by_time("recipes1.txt", 20)
    for recipe in found_recipes:
        print(recipe)

    
    found_recipes = search_by_ingredient("recipes1.txt", "eggs")
    for recipe in found_recipes:
        print(recipe)