"""Sample transaction ingestion script for development."""
import os
import sys
from decimal import Decimal
from datetime import datetime, timedelta
import random

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "backend"))

try:
    from neo4j import GraphDatabase
except ImportError:
    print("Install neo4j: pip install neo4j")
    sys.exit(1)

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")


def create_sample_graph(driver):
    """Create sample users, accounts, transactions, devices, locations."""
    with driver.session() as session:
        # Users
        session.run("""
            MERGE (u:User {id: 'usr-001', email: 'user1@example.com'})
            MERGE (u2:User {id: 'usr-002', email: 'user2@example.com'})
            MERGE (u3:User {id: 'usr-003', email: 'user3@example.com'})
        """)
        # Accounts
        session.run("""
            MERGE (a:Account {id: 'acc-001', balance: 10000})
            MERGE (a2:Account {id: 'acc-002', balance: 5000})
            MERGE (a3:Account {id: 'acc-003', balance: 7500})
        """)
        # Relationships
        session.run("""
            MATCH (u:User {id: 'usr-001'}), (a:Account {id: 'acc-001'}) MERGE (u)-[:OWNS]->(a)
            MATCH (u:User {id: 'usr-002'}), (a:Account {id: 'acc-002'}) MERGE (u)-[:OWNS]->(a)
            MATCH (u:User {id: 'usr-003'}), (a:Account {id: 'acc-003'}) MERGE (u)-[:OWNS]->(a)
        """)
        # Sample transaction
        session.run("""
            MATCH (a:Account {id: 'acc-001'}), (a2:Account {id: 'acc-002'})
            CREATE (t:Transaction {id: 'tx-001', amount: 500, currency: 'INR', timestamp: datetime()})
            MERGE (a)-[:SENDS]->(t)-[:TO]->(a2)
        """)
    print("Sample graph created successfully.")


if __name__ == "__main__":
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    try:
        driver.verify_connectivity()
        create_sample_graph(driver)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.close()
