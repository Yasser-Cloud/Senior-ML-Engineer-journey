"""
LLM Fine-tuning with LoRA/QLoRA

TODO: Implement fine-tuning pipeline

Learning objectives:
1. Load base model with quantization
2. Configure LoRA adapters
3. Train on custom data
4. Save fine-tuned model
5. Merge adapters (optional)

Reference: LLM Twin Course Lessons 6-7
           See notebooks/llm_finetuning.ipynb for examples
"""

import argparse
from pathlib import Path
from typing import Optional


class LoRATrainer:
    """
    TODO: Implement LoRA fine-tuning
    
    Key components:
    - Base model loading with quantization
    - LoRA adapter configuration
    - Training loop
    - Evaluation
    - Saving
    """
    
    def __init__(
        self,
        base_model: str,
        output_dir: str,
        lora_r: int = 16,
        lora_alpha: int = 32,
        lora_dropout: float = 0.05,
        use_qlora: bool = True
    ):
        """
        TODO: Initialize trainer
        
        Args:
            base_model: Hugging Face model name or path
            output_dir: Directory to save fine-tuned model
            lora_r: LoRA rank
            lora_alpha: LoRA alpha
            lora_dropout: LoRA dropout
            use_qlora: Whether to use 4-bit quantization
        """
        raise NotImplementedError("Initialize LoRA trainer")
    
    def load_model(self):
        """
        TODO: Load base model with optional quantization
        
        Steps for QLoRA:
        1. Configure BitsAndBytes for 4-bit
        2. Load model in 4-bit
        3. Prepare for k-bit training
        """
        raise NotImplementedError("Load model")
    
    def configure_lora(self):
        """
        TODO: Configure LoRA adapters
        
        Use peft library to:
        1. Create LoRA config
        2. Apply to model
        3. Print trainable parameters
        """
        raise NotImplementedError("Configure LoRA")
    
    def load_data(self, train_path: str, val_path: str = None):
        """
        TODO: Load training data
        
        Args:
            train_path: Path to training data
            val_path: Path to validation data
        """
        raise NotImplementedError("Load data")
    
    def train(
        self,
        num_epochs: int = 3,
        batch_size: int = 4,
        learning_rate: float = 2e-4,
        warmup_steps: int = 100,
        logging_steps: int = 10,
        eval_steps: int = 100
    ):
        """
        TODO: Run training
        
        Consider:
        - Gradient accumulation
        - Mixed precision (fp16/bf16)
        - Learning rate scheduler
        - Early stopping
        - Logging (wandb/mlflow)
        
        Args:
            num_epochs: Number of training epochs
            batch_size: Batch size per device
            learning_rate: Learning rate
            warmup_steps: Number of warmup steps
            logging_steps: Steps between logging
            eval_steps: Steps between evaluations
        """
        raise NotImplementedError("Run training")
    
    def save_model(self, merge: bool = False):
        """
        TODO: Save fine-tuned model
        
        Options:
        1. Save adapters only (smaller)
        2. Merge adapters with base model (larger, standalone)
        
        Args:
            merge: Whether to merge adapters with base model
        """
        raise NotImplementedError("Save model")


def main(args):
    """
    TODO: Orchestrate fine-tuning
    """
    trainer = LoRATrainer(
        base_model=args.model,
        output_dir=args.output,
        lora_r=args.lora_r,
        use_qlora=args.use_qlora
    )
    
    trainer.load_model()
    trainer.configure_lora()
    trainer.load_data(args.train_data, args.val_data)
    trainer.train(
        num_epochs=args.epochs,
        batch_size=args.batch_size
    )
    trainer.save_model(merge=args.merge)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, required=True, help="Base model name")
    parser.add_argument("--output", type=str, required=True, help="Output directory")
    parser.add_argument("--train_data", type=str, required=True, help="Training data path")
    parser.add_argument("--val_data", type=str, default=None, help="Validation data path")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch_size", type=int, default=4)
    parser.add_argument("--lora_r", type=int, default=16)
    parser.add_argument("--use_qlora", action="store_true")
    parser.add_argument("--merge", action="store_true", help="Merge adapters after training")
    
    args = parser.parse_args()
    main(args)
