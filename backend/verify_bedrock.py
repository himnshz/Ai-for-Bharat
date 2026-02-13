import asyncio
import os
from dotenv import load_dotenv
from ai.bedrock_client import BedrockClient

# Load env vars
load_dotenv()

async def main():
    print("Testing Bedrock Client...")
    print(f"Region: {os.getenv('AWS_REGION')}")
    print(f"Access Key: {os.getenv('AWS_ACCESS_KEY_ID')[:5]}...")
    
    client = BedrockClient()
    try:
        response = await client.generate_text("Say hello")
        print("\nResponse:", response)
    except Exception as e:
        print("\nERROR DETAILS:")
        print(e)

if __name__ == "__main__":
    asyncio.run(main())
