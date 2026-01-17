"""
Extraction results merging module.

This module combines extraction results from multiple chunks into
a single consolidated summary, handling duplicates and conflicts.
"""

import json
import logging
from collections import defaultdict

logger = logging.getLogger(__name__)


def merge_extractions(chunk_outputs: list) -> dict:
    """
    Merge extraction results from multiple chunks.
    
    Combines results from different chunks while avoiding duplicates,
    converting complex types to strings for concatenation.
    
    Args:
        chunk_outputs (list): List of extraction results from each chunk
        
    Returns:
        dict: Merged extraction results with consolidated values
    """
    if not chunk_outputs:
        logger.warning("No chunk outputs provided for merging")
        return {}
    
    merged = defaultdict(list)

    try:
        for chunk_idx, output in enumerate(chunk_outputs):
            if not isinstance(output, dict):
                logger.warning(f"Chunk {chunk_idx} output is not a dict, skipping")
                continue
                
            for field, value in output.items():
                if value:
                    # Convert value to string, handling dicts and lists
                    if isinstance(value, (dict, list)):
                        value_str = json.dumps(value)
                    else:
                        value_str = str(value).strip()
                    
                    # Avoid duplicates
                    if value_str and value_str not in merged[field]:
                        merged[field].append(value_str)
                        logger.debug(f"Added to {field}: {value_str[:50]}")

        # Convert lists to single strings
        final = {}
        for field, values in merged.items():
            final[field] = " ".join(values)
            logger.info(f"Merged {field}: {len(values)} values combined")
        
        logger.info(f"Merge complete: {len(final)} fields consolidated")
        return final
        
    except Exception as e:
        logger.error(f"Error merging extractions: {str(e)}")
        raise ValueError(f"Failed to merge extractions: {str(e)}") from e
