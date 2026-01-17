"""
Information extraction module using LLM.

This module extracts structured information from text chunks
using an LLM and converts responses to JSON format.
"""

import json
import logging
import re
from config import FIELDS

logger = logging.getLogger(__name__)


def _clean_json_response(response: str) -> str:
    """
    Remove markdown code blocks from LLM response if present.
    
    Args:
        response (str): Raw LLM response
        
    Returns:
        str: Cleaned JSON string
    """
    response = response.strip()
    
    # Remove opening markdown (```json or ```)
    if response.startswith("```"):
        response = response.lstrip("`")
        response = response.lstrip("json").strip()
    
    # Remove closing markdown
    if response.endswith("```"):
        response = response.rstrip("`").strip()
    
    return response


def extract_from_chunk(llm, chunk_text: str) -> dict:
    """
    Extract structured information from a text chunk using LLM.
    
    Args:
        llm (callable): LLM function that takes a prompt and returns text
        chunk_text (str): Text chunk to extract information from
        
    Returns:
        dict: Extracted information with fields from FIELDS config
        
    Raises:
        ValueError: If chunk_text is empty or LLM call fails
    """
    if not chunk_text or not chunk_text.strip():
        logger.warning("Empty chunk text provided for extraction")
        return {field: None for field in FIELDS}
    
    prompt = f"""You are an information extractor.

Extract ONLY factual information from the text below.

Fields: {FIELDS}

Rules:
- If a field is not mentioned, return null
- Do NOT invent information
- Output valid JSON only
- No explanations

Text:
{chunk_text}
"""

    try:
        logger.debug("Calling LLM for extraction")
        response = llm(prompt)
        
        # Clean markdown from response
        cleaned_response = _clean_json_response(response)
        
        # Parse JSON
        extracted_data = json.loads(cleaned_response)
        logger.debug(f"Successfully extracted: {list(extracted_data.keys())}")
        return extracted_data
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON parsing error: {str(e)}")
        logger.debug(f"Failed to parse response: {response[:200]}")
        return {field: None for field in FIELDS}
    except Exception as e:
        logger.error(f"Extraction error: {str(e)}")
        return {field: None for field in FIELDS}
