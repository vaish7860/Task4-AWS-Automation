\# AWS EC2 Automation



\## Project Overview

This project uses Python and Boto3 to automate the process of checking running EC2 instances in AWS.



\## Features

\- Connects to AWS EC2.

\- Lists all running EC2 instances in the configured region.

\- Displays instance ID, instance type and tags.

\- Filters instances using tag key and value.

\- Displays a basic cost estimate summary.



\## Configuration

\- AWS Region: us-east-1

\- Tag Key: Environment

\- Tag Value: dev



Note: These tag values are examples and can be modified according to the team's tagging policy.



\## Requirements

\- Python

\- Boto3

\- AWS CLI

\- AWS credentials with EC2 read-only permissions



\## Installation

Install Boto3:



&#x20;   python -m pip install boto3



\## Execution

Run the script:



&#x20;   python ec2\_automation.py



\## Output

The script executed successfully.



\- Total running EC2 instances: 0

\- Matching instances: 0

\- Estimated EC2 compute cost: $0.00



\## Cost Estimation

The script displays a basic cost summary based on the current EC2 inventory. It does not calculate actual AWS billing or instance-specific hourly prices.

