"""
Gradio Demo for AI SaaS

TODO: Build a quick Gradio demo for your ML model

Learning objectives:
1. Create Gradio interface
2. Connect to FastAPI backend
3. Handle authentication (basic)
4. Deploy to Hugging Face Spaces

Reference: https://gradio.app/docs
"""

import gradio as gr
import requests
from typing import Optional

# Configuration
API_URL = "http://localhost:8000"


def predict(text: str, api_token: str) -> str:
    """
    TODO: Call prediction API
    
    Args:
        text: User input
        api_token: JWT token for authentication
        
    Returns:
        AI response
    """
    raise NotImplementedError("Implement prediction")


def create_interface():
    """
    TODO: Create Gradio interface
    
    Components:
    - Text input
    - Token input (password type)
    - Submit button
    - Output display
    """
    
    with gr.Blocks(title="AI SaaS Demo") as demo:
        gr.Markdown("# AI SaaS Demo")
        gr.Markdown("Enter your question and API token")
        
        with gr.Row():
            with gr.Column():
                text_input = gr.Textbox(
                    label="Your question",
                    placeholder="Ask something...",
                    lines=3
                )
                token_input = gr.Textbox(
                    label="API Token",
                    placeholder="Paste your JWT token",
                    type="password"
                )
                submit_btn = gr.Button("Submit", variant="primary")
            
            with gr.Column():
                output = gr.Textbox(
                    label="AI Response",
                    lines=10
                )
        
        # TODO: Connect submit button
        submit_btn.click(
            fn=predict,
            inputs=[text_input, token_input],
            outputs=output
        )
        
        # Examples
        gr.Examples(
            examples=[
                ["What is machine learning?", ""],
                ["Explain neural networks", ""],
                ["What is RAG?", ""],
            ],
            inputs=[text_input, token_input]
        )
    
    return demo


# Create and launch
demo = create_interface()

if __name__ == "__main__":
    demo.launch()
