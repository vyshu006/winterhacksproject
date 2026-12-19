
import boto3

# Connect to Amazon S3
s3 = boto3.client("s3", region_name="ap-south-1")

# Our project bucket
bucket_name = "andaaz-se-videos-uniqueid1"

# Check access to our specific bucket
response = s3.list_objects_v2(
    Bucket=bucket_name,
    MaxKeys=5
)

print("Connected to Andaaz Se S3 successfully!")
print("Bucket:", bucket_name)
print("Number of existing files:", response.get("KeyCount", 0))
