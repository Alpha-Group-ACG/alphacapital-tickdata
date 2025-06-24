import json
from fastapi import Depends, FastAPI, HTTPException, status

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from contextlib import asynccontextmanager

import boto3
from botocore.exceptions import ClientError

import firebase_admin
from firebase_admin import auth, credentials




# api_key_header = APIKeyHeader(name="X-API-Key")

security = HTTPBearer()

async def authenticate(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        return auth.verify_id_token(token)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )



def get_secret(secret_name = "prod/alphacapital", region_name="eu-west-2"):
    session = boto3.session.Session()
    client = session.client(
        service_name="secretsmanager",
        region_name=region_name
    )

    try:
        # print(client.list_secrets())
        response = client.get_secret_value(SecretId=secret_name)
        secret = json.loads(response['SecretString'])
        # print(secret,"\n\n\n")
        return secret["alphacapital"]['base']
    except ClientError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch secret: {e.response['Error']['Message']}"
        )



@asynccontextmanager
async def lifespan(app: FastAPI):
    # Code here runs BEFORE the app starts
    secrets = get_secret()
    # Initialize Firebase
    cred = credentials.Certificate(secrets['GOOGLE_APPLICATION_CREDENTIALS'])
    firebase_admin.initialize_app(cred)
    
    yield  # App runs here
    
    # # Code here runs AFTER the app shuts down
    print("Shutting down...")
    # await close_database()
