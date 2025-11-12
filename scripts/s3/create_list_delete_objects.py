import boto3

s3 = boto3.client('s3',
                  region_name='us-east-1',
                  aws_access_key_id='DUMMYACCESSKEY1234567890',
                  aws_secret_access_key='DUMMYSECRETKEY1234567890DUMMYSECRETKEY1234567890')

# Upload a file to an S3 bucket as an object
s3.upload_file('utilities/sample_s3_file.csv',
               'sample-data-files-klp',
               'sample_file.csv')

print('File uploaded successfully.')

# List objects in the S3 bucket
response = s3.list_objects_v2(Bucket = 'sample-data-files-klp')
print('Objects in bucket:', response.get('Contents',[])) # Use get with default empty list to avoid KeyError if bucket is empty

# Iterate over the objects and print their key and size
for obj in response.get('Contents',[]): 
    print(f"Object Key : {obj['Key']}. Object Size : {obj['Size']} bytes")


# Get object metadata and print it
response = s3.head_object(Bucket='sample-data-files-klp', 
                       Key='sample_file.csv')

# Print the size of the uploaded object
print(f"Size of sample_file.csv Object : {response['ContentLength']} bytes")