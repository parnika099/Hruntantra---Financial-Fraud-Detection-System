// R̥ṇaTantra Financial Knowledge Graph Schema
// Run against Neo4j to create constraints and indexes

// Constraints for uniqueness
CREATE CONSTRAINT user_id IF NOT EXISTS FOR (u:User) REQUIRE u.id IS UNIQUE;
CREATE CONSTRAINT account_id IF NOT EXISTS FOR (a:Account) REQUIRE a.id IS UNIQUE;
CREATE CONSTRAINT transaction_id IF NOT EXISTS FOR (t:Transaction) REQUIRE t.id IS UNIQUE;
CREATE CONSTRAINT device_id IF NOT EXISTS FOR (d:Device) REQUIRE d.id IS UNIQUE;
CREATE CONSTRAINT location_id IF NOT EXISTS FOR (l:Location) REQUIRE l.id IS UNIQUE;

// Indexes for common queries
CREATE INDEX user_email IF NOT EXISTS FOR (u:User) ON (u.email);
CREATE INDEX account_balance IF NOT EXISTS FOR (a:Account) ON (a.balance);
CREATE INDEX transaction_timestamp IF NOT EXISTS FOR (t:Transaction) ON (t.timestamp);
CREATE INDEX transaction_amount IF NOT EXISTS FOR (t:Transaction) ON (t.amount);

// Example: Create sample graph (optional, for development)
// MERGE (u:User {id: 'usr-001', email: 'user1@example.com'})
// MERGE (a:Account {id: 'acc-001', balance: 10000})
// MERGE (u)-[:OWNS]->(a);
