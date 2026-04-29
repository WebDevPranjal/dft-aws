import boto3
import json

ec2 = boto3.client('ec2')

AMI_ID = "ami-0abcdef1234567890"
INSTANCE_TYPE = "c5.large"
KEY_NAME = "your-key"
SECURITY_GROUP = "sg-xxxxxx"

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    user_data_script = f"""#!/bin/bash
    apt update -y
    apt install -y awscli

    aws s3 cp s3://{bucket}/{key} /home/ubuntu/input.inp
    /home/ubuntu/orca input.inp > output.out
    aws s3 cp output.out s3://{bucket}/results/output.out

    shutdown -h now
    """

    response = ec2.run_instances(
        ImageId=AMI_ID,
        InstanceType=INSTANCE_TYPE,
        KeyName=KEY_NAME,
        SecurityGroupIds=[SECURITY_GROUP],
        MinCount=1,
        MaxCount=1,
        UserData=user_data_script
    )

    return {
        "statusCode": 200,
        "body": json.dumps("EC2 instance launched")
    }
