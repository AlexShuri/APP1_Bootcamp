import json
try:
    with open("input.txt", "r") as file:
        data = json.load(file)
        com_list = data["list1"] + data["list2"]
        com_list.sort(key=lambda x: x["year"])
        result = {"list0" : com_list}
    with open("output.txt", "w") as file:
        json.dump(result, file, indent=4)
        pass
except FileNotFoundError:
    print("File not found")
except json.decoder.JSONDecodeError:
    print("Invalid JSON")
