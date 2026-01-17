"""
Configuration constants for the deck builder application.
"""

# LLM Configuration
GROQ_MODEL = "llama-3.3-70b-versatile"
LLM_TEMPERATURE = 0.2   
LLM_TIMEOUT = 60  
LLM_MAX_RETRIES = 3  

# Text Processing Configuration
DEFAULT_CHUNK_SIZE = 500  # words per chunk
DEFAULT_OVERLAP = 50  # words overlap between chunks
MIN_CHUNK_SIZE = 100
MAX_CHUNK_SIZE = 2000

# Output Configuration
OUTPUT_DIR = "output"
OUTPUT_FILENAME = "deck.html"
MAX_CONTENT_PREVIEW_CHARS = 150

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Field extraction
EXTRACTION_FIELDS = [
    "company_intro",
    "problem",
    "solution",
    "market",
    "economic_status",
    "financials",
    "funding_raised",
    "team",
    "conclusion"
]

# Fallback content for missing fields
FALLBACK_ECONOMIC_STATUS = """Pre-revenue stage with early growth initiatives
* Focused on product-market fit and customer acquisition
* Strategic investments in platform development and team expansion
* Positioned for rapid scaling upon achieving revenue milestones"""

FALLBACK_FINANCIALS_TEMPLATE = """Subscription-based SaaS model with tiered pricing
* Recurring revenue streams for sustainable growth
* Flexible pricing tiers to serve diverse customer segments
* Funded with {funding} to accelerate market expansion and product development"""
