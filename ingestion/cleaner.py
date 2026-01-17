"""
Text cleaning and preprocessing module.

This module handles cleaning raw text extracted from PDFs by removing
unnecessary whitespace, page markers, and common noise patterns.
"""

import re
import logging

logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """
    Clean and normalize text by removing noise and extra whitespace.
    
    Args:
        text (str): Raw text to clean
        
    Returns:
        str: Cleaned text with normalized whitespace
    """
    if not text:
        logger.warning("Empty text provided for cleaning")
        return ""
    
    try:
        # Remove extra spaces (multiple spaces -> single space)
        text = re.sub(r'\s+', ' ', text)

        # Remove page numbers like "Page 12"
        text = re.sub(r'Page \d+', '', text, flags=re.IGNORECASE)

        # Remove common footer/header noise
        text = re.sub(r'Confidential', '', text, flags=re.IGNORECASE)
        
        # Remove leading/trailing whitespace
        text = text.strip()
        
        logger.debug(f"Text cleaned successfully, length: {len(text)} chars")
        return text
    except Exception as e:
        logger.error(f"Error cleaning text: {str(e)}")
        raise ValueError(f"Failed to clean text: {str(e)}") from e
