"""
Kafka Streaming Pipeline

TODO: Implement real-time streaming with Kafka

Learning objectives:
1. Create Kafka producer
2. Create Kafka consumer
3. Serialize/deserialize messages
4. Handle streaming data

Reference: DE Zoomcamp Module 7
"""

import argparse
import json
from typing import Callable, Any


class KafkaProducerWrapper:
    """
    TODO: Implement Kafka producer wrapper
    """
    
    def __init__(self, bootstrap_servers: str = "localhost:9092"):
        """
        TODO: Initialize producer
        
        Consider:
        - Bootstrap servers
        - Serialization
        - Acknowledgments
        - Retries
        """
        raise NotImplementedError("Initialize Kafka producer")
    
    def send(self, topic: str, message: Any, key: str = None):
        """
        TODO: Send message to topic
        
        Args:
            topic: Kafka topic name
            message: Message to send (will be serialized)
            key: Optional message key
        """
        raise NotImplementedError("Implement message sending")
    
    def close(self):
        """TODO: Close producer"""
        raise NotImplementedError("Close producer")


class KafkaConsumerWrapper:
    """
    TODO: Implement Kafka consumer wrapper
    """
    
    def __init__(
        self,
        topic: str,
        bootstrap_servers: str = "localhost:9092",
        group_id: str = None
    ):
        """
        TODO: Initialize consumer
        
        Consider:
        - Bootstrap servers
        - Consumer group
        - Auto offset reset
        - Deserialization
        """
        raise NotImplementedError("Initialize Kafka consumer")
    
    def consume(self, handler: Callable[[Any], None], max_messages: int = None):
        """
        TODO: Consume messages from topic
        
        Args:
            handler: Function to process each message
            max_messages: Optional max messages to consume
        """
        raise NotImplementedError("Implement message consumption")
    
    def close(self):
        """TODO: Close consumer"""
        raise NotImplementedError("Close consumer")


def produce_demo_messages(topic: str, bootstrap_servers: str):
    """
    TODO: Create a demo producer that sends sample messages
    
    Use this for testing your pipeline:
    - Create sample events
    - Send to Kafka topic
    - Print confirmation
    """
    print("TODO: Implement demo producer")


def consume_messages(topic: str, bootstrap_servers: str):
    """
    TODO: Create a consumer that processes messages
    
    Steps:
    - Connect to topic
    - Process each message
    - Print or store results
    """
    print("TODO: Implement consumer")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["produce", "consume"], required=True)
    parser.add_argument("--topic", type=str, default="ml-events")
    parser.add_argument("--bootstrap", type=str, default="localhost:9092")
    
    args = parser.parse_args()
    
    if args.mode == "produce":
        produce_demo_messages(args.topic, args.bootstrap)
    else:
        consume_messages(args.topic, args.bootstrap)


if __name__ == "__main__":
    main()
