"""
SageMaker Deployment

TODO: Deploy LLM to AWS SageMaker

Learning objectives:
1. Package model for SageMaker
2. Create endpoint configuration
3. Deploy to real-time endpoint
4. Set up auto-scaling

Reference: LLM Twin Course Lesson 9
"""

import argparse
import json
import boto3
from typing import Optional


class SageMakerDeployer:
    """
    TODO: Implement SageMaker deployment
    
    Key steps:
    1. Create model package
    2. Create endpoint configuration
    3. Create/update endpoint
    4. Test endpoint
    """
    
    def __init__(
        self,
        region: str = "us-east-1",
        role_arn: str = None
    ):
        """
        TODO: Initialize SageMaker client
        
        Args:
            region: AWS region
            role_arn: IAM role ARN for SageMaker
        """
        raise NotImplementedError("Initialize SageMaker client")
    
    def create_model(
        self,
        model_name: str,
        model_data: str,
        image_uri: str,
        env_vars: dict = None
    ):
        """
        TODO: Create SageMaker model
        
        Args:
            model_name: Name for the model
            model_data: S3 path to model artifacts
            image_uri: ECR image URI for inference
            env_vars: Environment variables
        """
        raise NotImplementedError("Create model")
    
    def create_endpoint_config(
        self,
        config_name: str,
        model_name: str,
        instance_type: str = "ml.g5.xlarge",
        initial_instance_count: int = 1
    ):
        """
        TODO: Create endpoint configuration
        
        Consider:
        - Instance type (GPU for LLMs)
        - Instance count
        - Auto-scaling configuration
        
        Args:
            config_name: Configuration name
            model_name: Model to use
            instance_type: EC2 instance type
            initial_instance_count: Number of instances
        """
        raise NotImplementedError("Create endpoint config")
    
    def create_endpoint(
        self,
        endpoint_name: str,
        config_name: str
    ):
        """
        TODO: Create/update endpoint
        
        Args:
            endpoint_name: Name for the endpoint
            config_name: Configuration to use
        """
        raise NotImplementedError("Create endpoint")
    
    def test_endpoint(
        self,
        endpoint_name: str,
        test_input: dict
    ) -> dict:
        """
        TODO: Test endpoint with sample input
        
        Args:
            endpoint_name: Endpoint to test
            test_input: Test payload
            
        Returns:
            Model response
        """
        raise NotImplementedError("Test endpoint")
    
    def delete_endpoint(self, endpoint_name: str):
        """
        TODO: Delete endpoint (cleanup)
        
        Args:
            endpoint_name: Endpoint to delete
        """
        raise NotImplementedError("Delete endpoint")


def main(args):
    """
    TODO: Orchestrate deployment
    """
    deployer = SageMakerDeployer(region=args.region)
    
    deployer.create_model(
        model_name=args.model_name,
        model_data=args.model_data,
        image_uri=args.image_uri
    )
    
    deployer.create_endpoint_config(
        config_name=f"{args.model_name}-config",
        model_name=args.model_name,
        instance_type=args.instance_type
    )
    
    deployer.create_endpoint(
        endpoint_name=args.endpoint_name,
        config_name=f"{args.model_name}-config"
    )
    
    print(f"Endpoint {args.endpoint_name} created!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", type=str, default="us-east-1")
    parser.add_argument("--model_name", type=str, required=True)
    parser.add_argument("--model_data", type=str, required=True)
    parser.add_argument("--image_uri", type=str, required=True)
    parser.add_argument("--endpoint_name", type=str, required=True)
    parser.add_argument("--instance_type", type=str, default="ml.g5.xlarge")
    
    args = parser.parse_args()
    main(args)
