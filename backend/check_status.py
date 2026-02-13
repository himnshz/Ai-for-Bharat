import boto3
import os
import json
from dotenv import load_dotenv
from botocore.exceptions import ClientError

load_dotenv()

def check_bedrock():
    print("--- Checking AWS Bedrock Status ---")
    print(f"Region: {os.getenv('AWS_REGION')}")
    print(f"Access Key ID: {os.getenv('AWS_ACCESS_KEY_ID')}")
    
    client = boto3.client("bedrock-runtime", region_name=os.getenv("AWS_REGION", "us-east-1"))
    
    # Test Model: Claude 3 Haiku (since that's what we set in the code)
    model_id = "anthropic.claude-3-haiku-20240307-v1:0"
    
    print(f"\nAttempting to invoke model: {model_id}")
    
    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 100,
        "messages": [
            {
                "role": "user",
                "content": [{"type": "text", "text": "Test connection"}]
            }
        ],
        "temperature": 0.5,
    }
    
    try:
        response = client.invoke_model(
            modelId=model_id,
            body=json.dumps(body)
        )
        response_body = json.loads(response.get("body").read())
        print("\n✅ SUCCESS: AWS Bedrock is working!")
        print("Response:", response_body.get("content", [])[0].get("text"))
        
    except ClientError as e:
        print(f"\n❌ AWS ERROR: {e}")
        print("\nReason for failure:")
        if "ThrottlingException" in str(e):
            print("- Your AWS account is currently THROTTLED (Quota Exceeded).")
        elif "ResourceNotFoundException" in str(e):
            print(f"- The model {model_id} is NOT ENABLED in your AWS account.")
        elif "AccessDeniedException" in str(e):
            print("- Your IAM credentials do not have permission to access Bedrock.")
        else:
            print("- Unknown AWS Client Error.")
            
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")

if __name__ == "__main__":
    check_bedrock()
