import asyncio
import os
import logging
import sys
from dotenv import load_dotenv
from ai.bedrock_client import BedrockClient

# Manually setup logger to see output
logger = logging.getLogger("bharat_content_ai")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(sys.stdout)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

# Load env vars
load_dotenv()

async def main():
    print("Testing Bedrock Client with DEBUG logging...")
    print(f"Region: {os.getenv('AWS_REGION')}")
    print(f"Access Key: {os.getenv('AWS_ACCESS_KEY_ID')[:5]}...")
    
    client = BedrockClient()
    try:
        response = await client.generate_text("Say hello")
        print("\n--- FINAL RESPONSE ---")
        print(response)
        print("----------------------")
    except Exception as e:
        print("\n!!! CRITICAL ERROR !!!")
        print(e)

if __name__ == "__main__":
    asyncio.run(main())
