import boto3

# AWS configuration
REGION = 'us-east-1'

# Tag filter configuration (example values)
FILTER_TAG_KEY = 'Environment'
FILTER_TAG_VALUE = 'dev'

# Connect to EC2
ec2 = boto3.client('ec2', region_name=REGION)

# Get running instances
response = ec2.describe_instances(
    Filters=[
        {'Name': 'instance-state-name', 'Values': ['running']}
    ]
)

print("RUNNING EC2 INSTANCES")
print("----------------------")

total_instances = 0
filtered_instances = 0

for reservation in response['Reservations']:
    for instance in reservation['Instances']:
        total_instances += 1

        tags = {
            tag['Key']: tag['Value']
            for tag in instance.get('Tags', [])
        }

        if tags.get(FILTER_TAG_KEY) == FILTER_TAG_VALUE:
            filtered_instances += 1

            print("\nInstance ID:", instance['InstanceId'])
            print("Instance Type:", instance['InstanceType'])
            print("Tags:", tags)

print("\nTOTAL RUNNING INSTANCES:", total_instances)
print("TAG FILTER:", FILTER_TAG_KEY, "=", FILTER_TAG_VALUE)
print("MATCHING INSTANCES:", filtered_instances)

print("\nCOST ESTIMATE SUMMARY")
print("----------------------")

if total_instances == 0:
    print("No running EC2 instances found.")
    print("Estimated EC2 instance compute cost: $0.00")
else:
    print("Running instances:", total_instances)
    print("Exact cost requires instance pricing and running hours.")
    print("This script does not calculate actual AWS billing.")