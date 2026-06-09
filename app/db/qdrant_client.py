import os
import logging
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from qdrant_client.http.exceptions import UnexpectedResponse

load_dotenv()

logger = logging.getLogger(__name__)

COLLECTION = "final_reports"
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# Initialize client but don't connect yet
client = None


def get_qdrant_client():
    """Get or initialize Qdrant client."""
    global client
    if client is None:
        client = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY,
        )
    return client


def init_qdrant():
    """Initialize Qdrant and create collection if needed."""
    try:
        if not QDRANT_URL or not QDRANT_API_KEY:
            logger.warning("Qdrant credentials not configured. Skipping Qdrant initialization.")
            return False
        
        qdrant_client = get_qdrant_client()
        existing = [c.name for c in qdrant_client.get_collections().collections]
        
        if COLLECTION not in existing:
            logger.info(f"Creating Qdrant collection: {COLLECTION}")
            qdrant_client.create_collection(
                collection_name=COLLECTION,
                vectors_config=VectorParams(
                    size=768,
                    distance=Distance.COSINE,
                ),
            )
            logger.info(f"Collection {COLLECTION} created successfully.")
        else:
            logger.info(f"Collection {COLLECTION} already exists.")
        
        logger.info("Qdrant initialized successfully.")
        return True
        
    except UnexpectedResponse as e:
        logger.error(f"Failed to connect to Qdrant at {QDRANT_URL}: {e}")
        logger.warning("Proceeding without Qdrant. Vector storage will be unavailable.")
        return False
    except Exception as e:
        logger.error(f"Unexpected error initializing Qdrant: {type(e).__name__}: {e}")
        logger.warning("Proceeding without Qdrant. Vector storage will be unavailable.")
        return False
