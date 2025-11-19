import os
import sys
import time
from anthropic import Anthropic
from dotenv import load_dotenv
from prompt_templates import TEMPLATES

# Load environment variables
load_dotenv()

# Initialize Anthropic client
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def get_llm_response(prompt):
    """
    Sends prompt to Claude and returns response with metrics
    """
    start_time = time.time()
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    
    end_time = time.time()
    response_time = end_time - start_time
    
    # Extract the text response
    response_text = response.content[0].text
    
    # Calculate metrics
    metrics = {
        "response_time": round(response_time, 2),
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "word_count": len(response_text.split()),
        "char_count": len(response_text)
    }
    
    return response_text, metrics

def compare_prompts(question):
    """
    Runs the question through all prompt templates and compares results
    """
    print(f"\n{'='*80}")
    print(f"QUESTION: {question}")
    print(f"{'='*80}\n")
    
    results = {}
    
    for template_name, template_func in TEMPLATES.items():
        print(f"Testing: {template_name} Template...")
        
        # Generate the prompt
        prompt = template_func(question)
        
        # Get response and metrics
        response, metrics = get_llm_response(prompt)
        
        # Store results
        results[template_name] = {
            "prompt": prompt,
            "response": response,
            "metrics": metrics
        }
        
        print(f"✓ Complete\n")
    
    return results

def display_results(results):
    """
    Pretty prints the comparison results
    """
    print(f"\n{'='*80}")
    print("RESULTS COMPARISON")
    print(f"{'='*80}\n")
    
    for template_name, data in results.items():
        print(f"--- {template_name.upper()} TEMPLATE ---\n")
        print(f"Prompt Used:")
        print(f"{data['prompt']}\n")
        print(f"Response:")
        print(f"{data['response']}\n")
        print(f"Metrics:")
        print(f"  • Response Time: {data['metrics']['response_time']}s")
        print(f"  • Input Tokens: {data['metrics']['input_tokens']}")
        print(f"  • Output Tokens: {data['metrics']['output_tokens']}")
        print(f"  • Word Count: {data['metrics']['word_count']}")
        print(f"  • Character Count: {data['metrics']['char_count']}")
        print(f"\n{'-'*80}\n")

if __name__ == "__main__":
    # Check if question was provided
    if len(sys.argv) < 2:
        print("Usage: python compare_prompts.py \"Your question here\"")
        print("\nExample:")
        print('python compare_prompts.py "What are the key considerations when implementing a RAG pipeline?"')
        sys.exit(1)
    
    # Get question from command line
    question = " ".join(sys.argv[1:])
    
    # Run comparison
    results = compare_prompts(question)
    
    # Display results
    display_results(results)
