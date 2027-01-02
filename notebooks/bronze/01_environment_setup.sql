-- Databricks notebook source
SHOW CATALOGS

-- COMMAND ----------

-- DBTITLE 1,Catalog - Top-level organization of data assets
CREATE CATALOG IF NOT EXISTS datamind_ai

-- COMMAND ----------

-- DBTITLE 1,Schema -	Logical grouping of tables and other objects
CREATE SCHEMA IF NOT EXISTS datamind_ai.landing;
CREATE SCHEMA IF NOT EXISTS datamind_ai.bronze;
CREATE SCHEMA IF NOT EXISTS datamind_ai.silver;
CREATE SCHEMA IF NOT EXISTS datamind_ai.gold;
CREATE SCHEMA IF NOT EXISTS datamind_ai.audit;

-- COMMAND ----------

-- DBTITLE 1,Volume - Stores and governs files
CREATE VOLUME IF NOT EXISTS datamind_ai.landing.raw_files;

-- COMMAND ----------

SHOW SCHEMAS IN datamind_ai;
SHOW VOLUMES IN datamind_ai.landing;
LIST '/Volumes/datamind_ai/landing/raw_files/';