import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. GET request - Fetch first 5 users
response = requests.get(f"{BASE_URL}/users", timeout=5)

if response.status_code == 200:
    users = response.json()

    for user in users[:5]:
        print(f"{user['id']} - {user['name']} - {user['email']}")


# 2. POST request - Create a new post
post_data = {
    "title": "Python API",
    "body": "Learning REST APIs",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=post_data,
    timeout=5
)

print(f"POST: {response.status_code}, id: {response.json()['id']}")


# 3. PUT request - Update entire post
put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Content",
    "userId": 1
}

put_response = requests.put(
    f"{BASE_URL}/posts/1",
    json=put_data,
    timeout=5
)


# 4. PATCH request - Update partial post
patch_data = {
    "title": "Partially Updated Title"
}

patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data,
    timeout=5
)


# 5. DELETE request
delete_response = requests.delete(
    f"{BASE_URL}/posts/1",
    timeout=5
)

print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)


# 6. GET non-existing post
response = requests.get(f"{BASE_URL}/posts/9999", timeout=5)

if response.status_code == 404:
    print(f"GET /posts/9999 -> {response.status_code} Not found")


# 7. Explain status codes
def explain_status(code):

    messages = {
        200: "OK - Request successful",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource does not exist",
        500: "Internal Server Error - Server problem",
        504:"Bad Gateway"
    }

    return messages.get(code, "Unknown status code")


print(explain_status(200))
print(explain_status(404))