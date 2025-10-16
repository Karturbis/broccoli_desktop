from zipfile import ZipFile
import json

def import_zip(zip_name) -> str:
    return "STRING"

def export_zip(outfile) -> str:
    return "string"

def broccoli_to_txt() -> str:
    infile = input("Please enter the name of the broccoli file to import from\n>> ")
    #if infile.endswith(".broccoli") or infile.endswith(".zip"):
    #    infile = import_zip(infile)
    #elif not infile.endswith(".json"):
    #    return "Invalid File"
    outfile = input("Please enter the name of the txt file to export to\n>> ")
    recipe: dict = {}
    with open(infile, "r", encoding="UTF-8") as reader:
        recipe = json.loads(reader.readline())
    with open(outfile, "w", encoding="UTF-8") as writer:
        writer.writelines(f"title: {recipe["title"]}\n\n")
        writer.writelines(f"description: {recipe["description"]}\n\n")
        writer.writelines(f"preparationTime: {recipe["preparationTime"]}\n\n")
        writer.writelines(f"servings: {recipe["servings"]}\n\n")
        writer.writelines(f"ingredients: {recipe["ingredients"]}\n\n")
        writer.writelines(f"directions: {recipe["directions"]}\n\n")
        writer.writelines(f"nutritionalValues: {recipe["nutritionalValues"]}\n\n")
        writer.writelines(f"source: {recipe["source"]}\n\n")
    return "Operation successful"

def txt_to_broccoli() -> str:
    infile = input("Please enter the name of the txt file to import from\n>> ")
    outfile = input("Please enter the name of the broccoli file to export to\n>> ")
    recipe: dict = {'categories': [], 'description': '',
                    'directions': '', 'imageName': '',
                    'ingredients': '', 'notes': '',
                    'nutritionalValues': '', 'preperationTime': '',
                    'servings': '', 'source': '',
                    'title': '', 'favorite': False}
    with open(infile, "r", encoding="utf-8") as reader:
        lines = reader.readlines()
        recipe_str = ""
        for line in lines:  # merge all lines into one string
            recipe_str = f"{recipe_str}{line}"
        recipe_list = recipe_str.split("\n\n")  # split the string where there is a blankline
        for i in recipe_list:  # add the data to the dict
            if i:
                key, value = i.split(": ", maxsplit=1)
                recipe[key] = value
    with open(outfile, "w", encoding="utf-8") as writer:
        json_data = json.dumps(recipe, ensure_ascii=False)
        writer.write(json_data)
    return "Operation successful!"


def main():
    try:
        task = int(input("Choose one of the following options:\n(0) Quit the Programm\n(1) Export broccoli recipe to txt file\n(2) Export a txt recipe to a broccoli file\n>> "))
        if task == 0:
            exit(0)
        elif task == 1:
            print(broccoli_to_txt())
        elif task == 2:
            print(txt_to_broccoli())
        else:
            print("Invalid option")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    while True:
        main()