-- SQL Scripts for Data Pipeline
--
-- TODO: Write your SQL queries
--
-- Reference: DE Zoomcamp Module 3

-- Create tables
-- TODO: Modify for your schema

CREATE TABLE IF NOT EXISTS users (
    user_id BIGINT PRIMARY KEY,
    name STRING,
    email STRING,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS events (
    event_id STRING,
    user_id BIGINT,
    event_type STRING,
    event_data JSON,
    timestamp TIMESTAMP
)
PARTITION BY DATE(timestamp);

-- Example queries
-- TODO: Write your analytical queries

-- Daily active users
-- SELECT 
--     DATE(timestamp) as date,
--     COUNT(DISTINCT user_id) as dau
-- FROM events
-- GROUP BY DATE(timestamp)
-- ORDER BY date;

-- User events summary
-- SELECT 
--     user_id,
--     event_type,
--     COUNT(*) as event_count
-- FROM events
-- GROUP BY user_id, event_type;
