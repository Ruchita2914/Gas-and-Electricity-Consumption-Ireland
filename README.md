Ruchita Raut 


# Gas Consumption Analysis

# Project Overview

This project analyses Ireland’s daily gas consumption and electricity generation

before and after the COVID-19 period. The objective of my project is to understand how gas

consumption varies across different customer types and how gas usage contributes

to electricity generation, specially in comparison with wind energy.


For my project i uses Python for data analysis, PostgreSQL for structured data storage,

Docker for database deployment, and Streamlit for dashboard visualization.


# Research Question

How does daily gas consumption vary across different customer types before and

after COVID-19, and which sectors contribute most to overall gas demand?


# Dataset Used

- GNC01.20251113T131123-3.CSV 


# Tools and Technologies

- Python (Pandas, Matplotlib, Seaborn)

- PostgreSQL

- Docker Desktop

- SQLAlchemy

- Streamlit

- Jupyter Notebook


# Database Setup (PostgreSQL using Docker)



PostgreSQL was deployed using Docker.  

A Docker volume is used to make sure persistent data storage.



# Docker Image

- postgres:15

# Docker Volume

- energy\_pgdata



# Docker Command Used

&nbsp;  bash

docker run -d --name energy-postgres \\

-p PORT_NUMBER \\

-e POSTGRES\_USER=student \\

-e POSTGRES\_YOUR_PASSWORD \\

-e POSTGRES\_DB=customer\_type \\

-v energy\_pgdata:/var/lib/postgresql/data \\

postgres:15



**# Database Connection (Python)**



The PostgreSQL database is accessed using SQLAlchemy from Python.



&nbsp;  python

from sqlalchemy import create\_engine



engine = create\_engine(
postgresql://student:student123@localhost:PORT_NUMBER/customer\_type

)

# Connection Validation

The database connection was confirmed by executing a test SQL query

to see the successful access to the PostgreSQL database.


  #python

from sqlalchemy import text

with engine.connect() as conn:

   result = conn.execute(text("SELECT CURRENT\_DATABASE();"))

   print(result.fetchone())


#Docker and Database imp note


PostgreSQL was deployed inside a Docker container using the official

postgres:15= image. 

A Docker volume (`energy\_pgdata`) it was attached to

make sure about continuous storage of the database.

Even if the container is stopped, the database data remains safe inside

the Docker volume and can be reused by restarting the container.



#The Data Extraction from PostgreSQL



After confirming the database connection, gas consumption data was

retrieved from PostgreSQL tables using SQL queries and it is loaded into

Pandas DataFrames for analysis.



# python

import pandas as pd


query = "SELECT \* FROM gas\_daily\_raw;"

gas\_data = pd.read\_sql(query, engine)


#Data Processing

The following data preprocessing steps were applied:\\


- Conversion of date columns into datetime format

- Aggregation of gas demand by customer type

- Handling missing or invalid values where required


# Key Analysis and Insights:

- Gas consumption differed meaningfully across different customer types.

- Power generation and large industrial sectors contributed the most to overall gas demand.

- Post-COVID demand exhibited increased variability across sectors.

- Gas demand showed a noticeable relationship with electricity generation trends.


# streamlit Visualisation and Dashboard :


A single-page Streamlit dashboard is  developed to visualise group-level insights.


1)Before running make sure about the libraries installed


pip install streamlit pandas matplotlib seaborn sqlalchemy psycopg2



2)Clean Data files required that is generated during data processing stage.

 make sure about the files exist a)gas\_daily\_consumption\_clean.csv (Ruchita Dataset)

				  b)covid\_gas\_clean\_2019\_2020.json

			 	  c)final\_APDV\_anuja\_dataset.csv


This datasets were stored and processed in PostgreSQL and for json and Mongodb and later for dashboard visualization it was exported.


3)Open Anaconda prompt and runs:

D:

cd Apdv\_dashboards

streamlit run app.py


where the dashboard includes:

- Daily gas demand comparison before and after COVID

- Customer type gas demand comparison

- Electricity generation trends (Gas vs Wind)

- Distribution of daily gas demand

- Gas demand versus electricity generation relationship


# How to Run the Project

1. Start Docker Desktop

2. PostgresSql was deployed using Docker with a continuous volume('enery\_pgdata').

  The database was created and read during development using SQLAlchemy.

3. Open Jupyter Notebook to explore and analyse the data.

4. Run the Streamlit dashboard using:


bash

streamlit run dashboard.py

--------------------------------------------------------------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------------------------------------------------------------











