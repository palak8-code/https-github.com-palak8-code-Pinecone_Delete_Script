from pinecone import Pinecone, PineconeException

# === Configuration ===
API_KEY = ""   # Replace with your API Key
INDEX_NAME = ""      # Replace with your index name
BATCH_SIZE = 100                    # Number of IDs to delete per request

try:
    # Step 1: Connect to Pinecone
    pc = Pinecone(api_key=API_KEY)

    # Step 2: Validate index
    indexes = [idx["name"] for idx in pc.list_indexes()]
    if INDEX_NAME not in indexes:
        print(f"❌ Index '{INDEX_NAME}' not found. Available indexes: {indexes}")
        exit(1)

    index = pc.Index(INDEX_NAME)
    print(f"✅ Connected to index: {INDEX_NAME}")

    # Step 3: Loop to fetch and delete IDs
    print("🔍 Fetching IDs in batches...")
    deleted_count = 0

    while True:
        # Fetch a small batch of vectors
        vectors = index.list_paginated(limit=BATCH_SIZE)
        ids = [v["id"] for v in vectors.get("vectors", [])]

        if not ids:
            break  # No more vectors to delete

        # Delete the batch
        index.delete(ids=ids)
        deleted_count += len(ids)
        print(f"🗑 Deleted {len(ids)} vectors (Total deleted: {deleted_count})")

    print(f"✅ Completed deletion. Total vectors deleted: {deleted_count}")

except PineconeException as e:
    print(f"❌ Pinecone API error: {e}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")

