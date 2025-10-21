def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    cat_id, name, age = parts
                    cats.append({"id": cat_id, "name": name, "age": age})
        return cats
    except FileNotFoundError:
        print(f"Error: file '{path}' not found.")
        return []
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
