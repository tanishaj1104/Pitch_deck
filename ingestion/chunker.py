"""
Text chunking module for splitting large texts into manageable pieces.

This module implements a sliding window approach to chunk text while
maintaining context overlap between chunks.
"""

import logging
from constants import DEFAULT_CHUNK_SIZE, DEFAULT_OVERLAP, MIN_CHUNK_SIZE

logger = logging.getLogger(__name__)


def chunk_text(text: str, chunk_size: int = DEFAULT_CHUNK_SIZE, 
               overlap: int = DEFAULT_OVERLAP) -> list:
    """
    Split text into overlapping chunks for processing.
    
    Uses a sliding window approach where chunks overlap to maintain context.
    
    Args:
        text (str): Text to chunk
        chunk_size (int): Number of words per chunk (default: 500)
        overlap (int): Number of words to overlap between chunks (default: 50)
        
    Returns:
        list: List of text chunks
        
    Raises:
        ValueError: If chunk_size or overlap values are invalid
    """
    if not text:
        logger.warning("Empty text provided for chunking")
        return []
    
    if chunk_size < MIN_CHUNK_SIZE:
        raise ValueError(f"Chunk size must be at least {MIN_CHUNK_SIZE} words")
    
    if overlap >= chunk_size:
        raise ValueError("Overlap cannot be greater than or equal to chunk size")
    
    try:
        words = text.split()
        total_words = len(words)
        
        if total_words < chunk_size:
            logger.debug(f"Text has only {total_words} words, returning as single chunk")
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(words):
            end = start + chunk_size
            chunk = words[start:end]
            chunks.append(" ".join(chunk))
            start = end - overlap
        
        logger.info(f"Created {len(chunks)} chunks from {total_words} words")
        return chunks
        
    except Exception as e:
        logger.error(f"Error chunking text: {str(e)}")
        raise ValueError(f"Failed to chunk text: {str(e)}") from e
