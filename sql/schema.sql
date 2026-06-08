-- ============================================================
-- Personal Finance Intelligence — PostgreSQL Schema
-- Run this in Supabase SQL Editor BEFORE importing CSVs
-- ============================================================

-- 1. Users table
CREATE TABLE users (
    user_id       INT PRIMARY KEY,
    first_name    VARCHAR(50) NOT NULL,
    last_name     VARCHAR(50) NOT NULL,
    email         VARCHAR(100) UNIQUE NOT NULL,
    city          VARCHAR(50) NOT NULL,
    join_date     DATE NOT NULL,
    monthly_income NUMERIC(10, 2) NOT NULL
);

-- 2. Merchants table (derived from transaction categories)
CREATE TABLE merchants (
    merchant_id   SERIAL PRIMARY KEY,
    merchant_name VARCHAR(100) UNIQUE NOT NULL,
    category      VARCHAR(50) NOT NULL
);

-- 3. Transactions table
CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY,
    user_id        INT NOT NULL REFERENCES users(user_id),
    date           DATE NOT NULL,
    amount         NUMERIC(12, 2) NOT NULL,
    category       VARCHAR(50) NOT NULL,
    merchant       VARCHAR(100) NOT NULL,
    city           VARCHAR(50) NOT NULL
);

-- 4. Indexes for query performance
CREATE INDEX idx_transactions_user_id ON transactions(user_id);
CREATE INDEX idx_transactions_date ON transactions(date);
CREATE INDEX idx_transactions_category ON transactions(category);
CREATE INDEX idx_transactions_merchant ON transactions(merchant);
CREATE INDEX idx_transactions_city ON transactions(city);
CREATE INDEX idx_transactions_user_date ON transactions(user_id, date);
CREATE INDEX idx_users_city ON users(city);
CREATE INDEX idx_users_join_date ON users(join_date);
