import boto3
import json
import logging
import os
import base64
import requests
import re
from botocore.exceptions import ClientError
from botocore.config import Config


logger = logging.getLogger("bharat_content_ai")

class BedrockClient:
    def __init__(self, region_name="us-east-1"):
        """
        Initialize Bedrock client.
        Uses AWS_BEARER_TOKEN_BEDROCK if present, otherwise default AWS credentials.
        """
        self.bearer_url = None
        self.client = None
        
        # Check for Custom Bearer Token
        bearer_token = os.environ.get("AWS_BEARER_TOKEN_BEDROCK")
        if bearer_token:
            try:
                # Expected format: bedrock-api-key-BASE64_URL
                if bearer_token.startswith("bedrock-api-key-"):
                    b64_part = bearer_token.split("bedrock-api-key-")[1]
                    decoded_url = base64.b64decode(b64_part).decode('utf-8')
                    if not decoded_url.startswith("http"):
                        decoded_url = "https://" + decoded_url
                    
                    # Dynamic Region Extraction
                    # Token format often contains: Credential=ASY...%2F20260213%2Feu-north-1%2Fbedrock%2F...
                    # We extract the region from there. Handles both / and %2F just in case.
                    region_match = re.search(r"Credential=.*?%2F\d{8}%2F([a-z0-9-]+)%2Fbedrock", decoded_url)
                    if not region_match:
                         # Try decoding first if regex failed on encoded
                         from urllib.parse import unquote
                         decoded_qs = unquote(decoded_url)
                         region_match = re.search(r"Credential=.*?/\d{8}/([^/]+)/bedrock", decoded_qs)

                    if region_match:
                        extracted_region = region_match.group(1)
                        logger.info(f"Extracted region from token: {extracted_region}")
                        
                        # Fix invalid hostnames by constructing the correct regional endpoint
                        if "bedrock.amazonaws.com" in decoded_url:
                             decoded_url = decoded_url.replace("bedrock.amazonaws.com", f"bedrock.{extracted_region}.amazonaws.com")
                             logger.info(f"Updated endpoint to Control Plane: {decoded_url}")
                    else:
                        logger.warning("Could not extract region from token. Using original URL.")

                    self.bearer_url = decoded_url
                    logger.info(f"Initialized Bedrock Client with Custom Bearer Token URL: {self.bearer_url}")
                else:
                    logger.warning("AWS_BEARER_TOKEN_BEDROCK found but invalid format. Expected 'bedrock-api-key-...'")
            except Exception as e:
                logger.error(f"Failed to decode AWS_BEARER_TOKEN_BEDROCK: {e}")


        # Fallback to standard Boto3 if no valid token
        if not self.bearer_url:
            try:
                # Configure retries for Throttling
                retry_config = Config(
                    retries={
                        'max_attempts': 5,
                        'mode': 'adaptive'
                    }
                )
                self.client = boto3.client("bedrock-runtime", region_name=region_name, config=retry_config)
                logger.info(f"Bedrock client initialized in region {region_name} using standard credentials with retries")
            except Exception as e:
                logger.error(f"Failed to initialize Bedrock client: {str(e)}")
                # Don't raise here, allow app to start, but generation will fail if called
                
    async def generate_text(self, prompt: str, model_id: str = "anthropic.claude-3-haiku-20240307-v1:0"):
        """
        Generates text using AWS Bedrock (Claude 3 / Messages API).
        Supports both Boto3 and Custom HTTP Bearer Token.
        """
        try:
            # Construct the request body for Claude 3 (Messages API)
            body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 1000,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ],
                "temperature": 0.7,
                "top_p": 0.9,
            }
            
            # CASE 1: Custom Bearer Token (Hackathon Proxy/Gateway)
            if self.bearer_url:
                logger.info("Invoking Bedrock via Custom Bearer Token URL")
                try:
                    response = requests.post(
                        self.bearer_url,
                        json=body,
                        headers={"Content-Type": "application/json"}
                    )
                    
                    if response.status_code != 200:
                       raise RuntimeError(f"Custom Bearer Token Error: {response.status_code} - {response.text}")
                    
                    response_body = response.json()
                    logger.info(f"Bedrock Response Body: {response_body}")
                    
                    content = response_body.get("content", [])
                    if content:
                        return content[0].get("text", "")
                    return ""

                except Exception as e:
                    logger.error(f"Bearer Token invocation failed: {e}")
                    raise e
                
            # CASE 2: Standard Boto3
            elif self.client:
                logger.info(f"Invoking Bedrock model via Boto3: {model_id}")
                try:
                    response = self.client.invoke_model(
                        modelId=model_id,
                        body=json.dumps(body)
                    )
                    response_body = json.loads(response.get("body").read())
                    logger.info(f"Bedrock Response Body keys: {response_body.keys()}")
                    
                    content = response_body.get("content", [])
                    if content:
                        return content[0].get("text", "")
                    return ""

                except ClientError as e:
                    logger.error(f"AWS Bedrock ClientError: {e}")
                    raise e
                    
            else:
                 raise RuntimeError("Bedrock Client not initialized (No Credentials or Token found)")

        except Exception as e:
            logger.error(f"Bedrock generation failed: {e}")
            raise e

    def _get_mock_response(self, prompt: str) -> str:
        """
        Returns deterministic mock content based on prompt keywords.
        """
        if "Translate" in prompt or "translation" in prompt.lower():
             return "Namaste! This is a mock translation because AWS Bedrock is currently throttled. (Simulation Mode)"
        
        return (
            "🚀 [MOCK CONTENT] \n\n"
            "Here is some amazing generated content for your request!\n\n"
            "Since AWS Bedrock is currently experiencing high traffic (Throttling), "
            "we are showing this simulation to demonstrate the frontend-backend integration works perfectly.\n\n"
            "✨ Key Highlights:\n"
            "- Feature 1: AI Integration is wired up.\n"
            "- Feature 2: Frontend receives data correctly.\n"
            "- Feature 3: Analytics will also work with this mock data.\n\n"
            "#BharatContentAI #MockMode #Testing"
        )
