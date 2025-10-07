# --- Sample Python Source Code with Data Elements ---

# 1. Primitive Data Types (Variables)
# A string (textual data)
user_name = "Alice" 

# An integer (whole number)
user_age = 30

# A float (number with a decimal point)
account_balance = 1543.75

# A boolean (True or False value)
is_active_user = True

# ---

# 2. Collection Data Structures
# A list (ordered, changeable collection)
product_inventory = ["Laptop", "Mouse", "Keyboard", "Monitor"]

# A tuple (ordered, unchangeable collection)
coordinates = (40.7128, -74.0060) # Latitude and Longitude of NYC

# A set (unordered collection of unique items)
unique_tags = {"tech", "electronics", "gadget", "tech"} 
# The duplicate "tech" is automatically ignored

# A dictionary (unordered collection of key-value pairs)
user_profile = {
    "name": user_name,
    "age": user_age,
    "email": "alice@example.com",
    "is_premium": False
}

# ---

# 3. Demonstration/Usage
print(f"User: {user_profile['name']}")
print(f"Age: {user_profile['age']}")
print(f"Inventory Count: {len(product_inventory)}")
print(f"Account Status: {'Active' if is_active_user else 'Inactive'}")

# Example of modifying a data element (list)
product_inventory.append("Webcam") 
print(f"Updated Inventory: {product_inventory}")
