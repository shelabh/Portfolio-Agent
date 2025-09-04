#!/usr/bin/env python3
"""
Neon DB Setup Script
Sets up the vector extension and creates the documents table for RAG pipeline
"""
import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def setup_neon_db():
    """Setup Neon DB with pgvector extension and documents table"""
    
    # Get database URL from environment
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("❌ DATABASE_URL not found in environment variables")
        print("Please set DATABASE_URL in your .env file")
        print("Example: postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/neondb")
        return False
    
    try:
        # Create engine
        engine = create_engine(database_url, future=True)
        
        print("🔗 Connecting to Neon DB...")
        
        with engine.begin() as conn:
            # Enable pgvector extension
            print("📦 Installing pgvector extension...")
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
            
            # Create documents table
            print("📋 Creating documents table...")
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS documents (
                    id TEXT PRIMARY KEY,
                    content TEXT NOT NULL,
                    metadata JSONB DEFAULT '{}',
                    embedding VECTOR(1536),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """))
            
            # Create index for vector similarity search
            print("🔍 Creating vector similarity index...")
            conn.execute(text("""
                CREATE INDEX IF NOT EXISTS documents_embedding_idx 
                ON documents USING ivfflat (embedding vector_cosine_ops) 
                WITH (lists = 100);
            """))
            
            # Create metadata index
            print("📊 Creating metadata index...")
            conn.execute(text("""
                CREATE INDEX IF NOT EXISTS documents_metadata_idx 
                ON documents USING gin (metadata);
            """))
            
            print("✅ Neon DB setup completed successfully!")
            print("📊 Table 'documents' is ready for vector operations")
            return True
            
    except Exception as e:
        print(f"❌ Error setting up Neon DB: {e}")
        return False

if __name__ == "__main__":
    success = setup_neon_db()
    sys.exit(0 if success else 1)
