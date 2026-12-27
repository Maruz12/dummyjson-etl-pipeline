# E-commerce ETL Pipeline (DummyJSON to PostgreSQL)

Containerized ETL pipeline that extracts paginated cart and product data from the DummyJSON API, transforms it using Pandas, and loads it idempotently into PostgreSQL with pre-configured analytical views.

## Tech Stack:
- **Language:** Python 3, Pandas
- **Database:** PostgreSQL 18
- **Containerization:** Docker, Docker Compose
- **Testing:** pytest



## Getting Started

1.Clone the repository:

  ```git clone https://github.com/Maruz12/dummyjson-etl-pipeline.git```
  
  ```cd dummyjson-etl-pipeline```
    
2.Create environment file:

  ```cp .env.example .env```
  
3.Run the pipeline:

  ```docker compose up --build```
  
4.Verify loaded data:

  ```docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "SELECT COUNT(*) FROM carts; SELECT COUNT(*) FROM products;"'```

5.Run unit tests:

  ```docker compose run --rm test```
  
6.Resetting the Database:
  
  ```docker compose down -v```
  
  ```docker compose up --build```
