"""
PDF text extraction module.

This module handles reading and extracting text from PDF files
using the PyPDF2 library.
"""

import logging
from PyPDF2 import PdfReader

logger = logging.getLogger(__name__)


def load_pdf_text(file_path: str) -> str:
    """
    Load and extract text from a PDF file.
    
    Args:
        file_path (str): Path to the PDF file to load
        
    Returns:
        str: Extracted text from all pages of the PDF
        
    Raises:
        FileNotFoundError: If the PDF file does not exist
        Exception: If PDF reading fails due to corruption or format issues
    """
    try:
        logger.debug(f"Loading PDF from: {file_path}")
        reader = PdfReader(file_path)
        
        if not reader.pages:
            logger.warning(f"PDF {file_path} has no pages")
            return ""
        
        full_text = []
        for page_num, page in enumerate(reader.pages, 1):
            try:
                text = page.extract_text()
                if text:
                    full_text.append(text)
                    logger.debug(f"Extracted text from page {page_num}")
            except Exception as e:
                logger.warning(f"Error extracting text from page {page_num}: {str(e)}")
                continue
        
        result = "\n".join(full_text)
        logger.info(f"Successfully extracted {len(full_text)} pages from PDF")
        return result
        
    except FileNotFoundError as e:
        logger.error(f"PDF file not found: {file_path}")
        raise FileNotFoundError(f"PDF file not found: {file_path}") from e
    except Exception as e:
        logger.error(f"Error loading PDF {file_path}: {str(e)}")
        raise Exception(f"Failed to load PDF {file_path}: {str(e)}") from e
