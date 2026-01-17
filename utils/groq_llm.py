"""
Groq LLM integration module.

This module handles communication with the Groq API for LLM tasks
including retry logic, error handling, and configuration.
"""

import os
import logging
import time
from dotenv import load_dotenv
from groq import Groq
from constants import GROQ_MODEL, LLM_TEMPERATURE, LLM_TIMEOUT, LLM_MAX_RETRIES

logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client = Groq(api_key=api_key.strip())


def groq_llm(prompt: str, model: str = GROQ_MODEL, 
             temperature: float = LLM_TEMPERATURE,
             timeout: int = LLM_TIMEOUT,
             max_retries: int = LLM_MAX_RETRIES) -> str:
    """
    Call Groq LLM API with retry logic and error handling.
    
    Args:
        prompt (str): The prompt to send to the LLM
        model (str): Model name to use (default: llama-3.3-70b-versatile)
        temperature (float): Temperature for response generation (default: 0.2)
        timeout (int): Request timeout in seconds (default: 60)
        max_retries (int): Maximum number of retry attempts (default: 3)
        
    Returns:
        str: LLM response text
        
    Raises:
        ValueError: If prompt is empty
        Exception: If API call fails after all retries
    """
    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty")
    
    retry_count = 0
    last_error = None
    
    while retry_count < max_retries:
        try:
            logger.debug(f"Calling Groq API (attempt {retry_count + 1}/{max_retries})")
            
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a precise information extraction and summarization assistant."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature,
                timeout=timeout
            )
            
            result = response.choices[0].message.content
            logger.info("Successfully received response from Groq API")
            return result
            
        except TimeoutError as e:
            last_error = e
            retry_count += 1
            logger.warning(f"Timeout error (attempt {retry_count}): {str(e)}")
            if retry_count < max_retries:
                wait_time = 2 ** retry_count  # Exponential backoff
                logger.info(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
                
        except Exception as e:
            last_error = e
            logger.error(f"Groq API error: {str(e)}")
            # For non-timeout errors, don't retry immediately
            if "rate_limit" in str(e).lower():
                retry_count += 1
                if retry_count < max_retries:
                    wait_time = 5 * (2 ** retry_count)
                    logger.info(f"Rate limited, waiting {wait_time} seconds before retry...")
                    time.sleep(wait_time)
            else:
                raise
    
    # If we've exhausted all retries
    raise Exception(
        f"Failed to get response from Groq API after {max_retries} attempts. "
        f"Last error: {str(last_error)}"
    ) from last_error
