from pymongo import MongoClient


def fetch_users():
    # 1. Connect to the MongoDB server
    # Use "mongodb://localhost:27017/" for local or your Atlas URI
    client = MongoClient("mongodb://localhost:27017/")

    # 2. Access the database and collection
    db = client["pythonpracticals"]
    collection = db["aiml"]

    try:
        # 3. Fetch all documents (find() returns a cursor)
        print("--- Fetching all users ---")
        users = collection.find()

        for user in users:
            # MongoDB returns data as Python Dictionaries
            print(f"Name: {user['name']} | Age: {user['age']} | City: {user['address']}")

        # 4. Fetch a specific user (Querying)
        print("\n--- Fetching users older than 30 ---")
        query = {"age": {"$lte": 20}}
        results = collection.find(query)

        for person in results:
            print(f"Found: {person['name']} ({person['age']})")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # 5. Close the connection
        client.close()


if __name__ == "__main__":
    fetch_users()