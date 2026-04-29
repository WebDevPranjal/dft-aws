# AWS Distributed DFT System

## Architecture
S3 -> Lambda -> EC2 -> S3

## Steps
1. Upload input file to S3
2. Lambda triggers
3. EC2 runs DFT (ORCA)
4. Output saved back to S3
5. EC2 auto shuts down

## Setup
- Configure IAM roles
- Update AMI ID
- Install ORCA in EC2 image
