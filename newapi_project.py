import requests
import json
import boto3
import os

# -------------------
# AWS S3 CONFIG
# -------------------
s3 = boto3.client(
    "s3",
    aws_access_key_id="---",
    aws_secret_access_key="---",
    region_name="ap-south-1"
)

BUCKET = "newapiproject123"
# FUNCTION
def fetch_and_upload():

    # 1. Fetch data from API
    url = "https://dummyjson.com/users?limit=200"
    response = requests.get(url)
    data = response.json()

    # 2. Keep LIMITED COLUMNS ONLY
    limited_data = []

    for user in data["users"]:
        limited_data.append({
            "id": user["id"],
            "firstname": user["firstName"],
            "age": user["age"],
            "email": user["email"]
        })

    # 3. Save to local JSON file
    filename = "limited_users.json"
    with open(filename, "w") as f:
        json.dump(limited_data, f, indent=4)

    print("Local file created:", filename)

    # 4. Upload to S3
    s3.upload_file(filename, BUCKET, filename)
    print("Uploaded to S3:", f"s3://{BUCKET}/{filename}")

# Run
fetch_and_upload()
