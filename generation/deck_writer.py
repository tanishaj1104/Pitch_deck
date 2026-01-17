"""
Deck section generation module.

This module generates formatted deck sections from extracted content
using an LLM to create investor-friendly presentations.
"""

import logging

logger = logging.getLogger(__name__)


def write_deck_section(llm, section_name: str, content: str) -> str:
    """
    Generate a formatted deck section using LLM.
    
    Creates a concise, investor-friendly section with proper formatting
    and bullet points.
    
    Args:
        llm (callable): LLM function that takes a prompt and returns text
        section_name (str): Name of the deck section
        content (str): Content to format into the section
        
    Returns:
        str: Formatted deck section text
        
    Raises:
        ValueError: If required arguments are missing
    """
    if not section_name or not content:
        logger.warning(f"Missing required arguments for section: {section_name}")
        return f"# {section_name}\n\nNo content available."
    
    prompt = f"""Write a concise section for a one-page investor teaser.

Section: {section_name}
Content:
{content}

Requirements:
- Max 3 bullet points
- Investor-friendly language
- Use only facts from the content provided
- Professional tone
- Include a brief introductory statement
"""

    try:
        logger.debug(f"Generating deck section: {section_name}")
        result = llm(prompt)
        logger.info(f"Successfully generated section: {section_name}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating deck section {section_name}: {str(e)}")
        # Return fallback section
        return f"## {section_name}\n\n{content}"
