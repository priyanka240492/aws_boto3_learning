import boto3

# Initialize a AWS session using your credentials
s3 = boto3.client('s3',
                  region_name='us-east-1',
                  aws_access_key_id='DUMMYACCESSKEY1234567890',
                  aws_secret_access_key='DUMMYSECRETKEY1234567890DUMMYSECRETKEY1234567890')

# List existing S3 buckets
response = s3.list_buckets()
print('Existing buckets:',response['Buckets'])

# Convert response['Buckets'] to json
import json

s3_buckets_json = json.dumps(response['Buckets'], indent=4, default=str)
print(s3_buckets_json)

# Create new S3 bucket
bucket_name = 'bucket-created-via-boto3-1234567890'
res = s3.create_bucket(Bucket=bucket_name)

print(f'Bucket {bucket_name} created successfully. Response: {res.keys()}')

# Delete the created bucket
s3.delete_bucket(Bucket = bucket_name)
print(f'Bucket {bucket_name} deleted successfully.')
