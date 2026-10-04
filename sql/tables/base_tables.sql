CREATE SEQUENCE IF NOT EXISTS merchant_id_seq START 1;

CREATE TABLE IF NOT EXISTS merchants (
    merchant_id INTEGER PRIMARY KEY DEFAULT nextval('merchant_id_seq'),
    merchant_name VARCHAR NOT NULL UNIQUE,
    normalized_merchant_name VARCHAR
);