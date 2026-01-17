"""
Main deck builder application.

This module orchestrates the entire deck building pipeline:
1. PDF loading and text extraction
2. Text cleaning and chunking
3. Information extraction using LLM
4. Results merging and consolidation
5. Deck generation and HTML output
"""

import os
import sys
import logging
from ingestion.pdf_loader import load_pdf_text
from ingestion.cleaner import clean_text
from ingestion.chunker import chunk_text
from extraction.extractor import extract_from_chunk
from extraction.merger import merge_extractions
from generation.deck_writer import write_deck_section
from generation.html_deck_generator import generate_html_deck
from utils.groq_llm import groq_llm
from constants import (
    OUTPUT_DIR, OUTPUT_FILENAME, 
    FALLBACK_ECONOMIC_STATUS,
    FALLBACK_FINANCIALS_TEMPLATE,
    LOG_LEVEL, LOG_FORMAT
)

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format=LOG_FORMAT
)
logger = logging.getLogger(__name__)


def build_deck(file_path: str) -> dict:
    """
    Build an investor deck from a PDF file.
    
    Orchestrates the entire pipeline: loading, cleaning, chunking,
    extracting, merging, and generating deck sections.
    
    Args:
        file_path (str): Path to the PDF file
        
    Returns:
        dict: Dictionary with section names as keys and formatted text as values
        
    Raises:
        FileNotFoundError: If PDF file doesn't exist
        Exception: If any stage of the pipeline fails
    """
    try:
        logger.info(f"Starting deck build from: {file_path}")
        
        # Step 1: Load PDF
        logger.info("Step 1: Loading PDF...")
        raw_text = load_pdf_text(file_path)
        logger.info(f"Loaded PDF successfully ({len(raw_text)} characters)")
        
        # Step 2: Clean text
        logger.info("Step 2: Cleaning text...")
        clean = clean_text(raw_text)
        logger.info(f"Text cleaned ({len(clean)} characters)")
        
        # Step 3: Chunk text
        logger.info("Step 3: Chunking text...")
        chunks = chunk_text(clean)
        logger.info(f"Created {len(chunks)} chunks")

        # Step 4: Extract information
        logger.info(f"Step 4: Extracting information from {len(chunks)} chunks...")
        extracted = []
        for i, chunk in enumerate(chunks, 1):
            logger.debug(f"  Extracting chunk {i}/{len(chunks)}...")
            result = extract_from_chunk(groq_llm, chunk)
            extracted.append(result)
            logger.debug(f"    Result keys: {list(result.keys())}")

        # Step 5: Merge extractions
        logger.info("Step 5: Merging extractions...")
        master_summary = merge_extractions(extracted)
        logger.info(f"Merged {len(master_summary)} sections")

        # Step 6: Generate deck sections
        logger.info("Step 6: Generating deck sections...")
        deck = {}
        for section, content in master_summary.items():
            logger.debug(f"  Writing section: {section}...")
            deck[section] = write_deck_section(groq_llm, section, content)
        
        logger.info(f"Successfully built deck with {len(deck)} sections")
        return deck
        
    except FileNotFoundError as e:
        logger.error(f"PDF file not found: {file_path}")
        raise
    except Exception as e:
        logger.error(f"Error building deck: {str(e)}", exc_info=True)
        raise


def save_deck_to_html(deck: dict, company_name: str = "DummyTech") -> str:
    """
    Save deck to HTML file.
    
    Args:
        deck (dict): Deck sections dictionary
        company_name (str): Company name for the deck
        
    Returns:
        str: Path to saved HTML file
        
    Raises:
        IOError: If file write fails
    """
    try:
        logger.info("Preparing deck data...")
        
        # Clean up deck data
        deck_data = {}
        for section, content in deck.items():
            cleaned_content = content.replace("**", "").replace("##", "")
            deck_data[section] = cleaned_content
        
        # Add fallback for missing financial info
        if not deck_data.get('financials') or deck_data['financials'].strip() == 'N/A':
            funding = deck_data.get('funding_raised', 'TBD')
            deck_data['financials'] = FALLBACK_FINANCIALS_TEMPLATE.format(funding=funding)
            logger.info("Added fallback financials section")
        
        # Add fallback for missing economic status
        if not deck_data.get('economic_status') or deck_data['economic_status'].strip() == 'N/A':
            deck_data['economic_status'] = FALLBACK_ECONOMIC_STATUS
            logger.info("Added fallback economic status section")
        
        # Generate HTML
        logger.info("Generating HTML...")
        html_content = generate_html_deck(company_name, deck_data)
        
        # Save to file
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        output_file = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        logger.info(f"Deck saved to {output_file}")
        return output_file
        
    except IOError as e:
        logger.error(f"Error saving HTML file: {str(e)}")
        raise


def main(pdf_file: str = "DummyTech_Investor_Detailed.pdf",
         company_name: str = "DummyTech",
         verbose: bool = False):
    """
    Main entry point for the deck builder.
    
    Args:
        pdf_file (str): Path to PDF file
        company_name (str): Company name
        verbose (bool): Enable verbose logging
    """
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)
        logger.debug("Verbose logging enabled")
    
    try:
        # Build deck
        logger.info("=" * 60)
        logger.info("DECK BUILDER STARTED")
        logger.info("=" * 60)
        
        deck = build_deck(pdf_file)
        
        # Save to HTML
        html_file = save_deck_to_html(deck, company_name)
        
        # Log completion
        logger.info("=" * 60)
        logger.info(f"DECK BUILDER COMPLETED SUCCESSFULLY")
        logger.info(f"Output: {html_file}")
        logger.info("=" * 60)
        
        # Print console summary
        print(f"\nDeck successfully generated and saved to: {html_file}\n")
        print("=" * 60)
        print("DECK SECTIONS GENERATED:")
        print("=" * 60)
        for section in deck.keys():
            print(f"  ✓ {section.upper()}")
        print("=" * 60)
        
        return html_file
        
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        print(f"\nError: {str(e)}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
