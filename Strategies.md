# Strategies for r/place 2022 Analysis
## DuckDB
- **Pros:**
- Ability to write exact SQL code
- Can query data without loading everything into memory
- Very fast, even for extremely large datasets
- **Cons:**
## Pandas
- **Pros:**
- I have used Pandas in other courses before, so I am similar with the syntax and ideas
- **Cons:**
- Must load dataset into memory chunk by chunk
- Extremely slow compared to both other methods
## Polars
- **Pros:**
- Very similar fast speed and lower memory usage as DuckDB
- **Cons:**
- Much harder to learn syntax than DuckDB and even pandas
## Final Thoughts
My favorite approach was using DuckDB because I liked being able to write exact SQL queries, and it was also the fastest approach.
I was initially unaware of how slow pandas actually are compared to these other methods, and although I know the syntax, I will probably not use pandas again.