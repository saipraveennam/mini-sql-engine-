Mini SQL Engine

This project is a simplified in‑memory SQL query engine built in Python that runs basic SQL queries on data loaded from a CSV file. It is designed to show how data can be selected, filtered, and aggregated without using a full database system.​



Project Overview

The engine loads a CSV file into memory as a list of dictionaries and exposes a command‑line interface (CLI) where the user can type SQL queries. The project includes a custom parser for a small subset of SQL and a query execution engine to apply SELECT, WHERE, and COUNT() operations.​



Repository Structure

parser.py – Parses a SQL string into a structured dictionary (SELECT columns, table name, WHERE clause).



engine.py – Executes the parsed query on in‑memory rows, handling filtering, projection, and COUNT() aggregation.



cli.py – Command‑line interface that loads a CSV file and provides a REPL for running queries.



samples/people.csv – Example CSV file with simple person data.



samples/orders.csv – Example CSV file with simple order data.



Setup Instructions

Install Python 3 on your system if it is not already installed.​



Clone or download this repository.



Open a terminal in the project root folder (mini\_sql\_engine).



Run the CLI application with:



bash

python cli.py

Running the CLI

When the program starts, it prompts for a CSV path.



Example: samples\\people.csv or samples/people.csv depending on your OS.



The CSV file is loaded into memory and the number of rows is displayed.



A prompt sql> appears, where you can type SQL queries.



Type exit or quit to leave the application.​



Supported SQL Grammar

The engine supports a specific subset of SQL:



SELECT and FROM

Select all columns:



SELECT \* FROM table\_name



Select specific columns:



SELECT col1, col2 FROM table\_name



The table\_name is parsed but not used to locate the file; the CSV to query is chosen at startup when you enter the file path.



WHERE Clause

A single optional WHERE clause is supported with one condition:



General form:



WHERE column op value



Supported comparison operators:



= (equal)



!= (not equal)



>



<



>=



<=​



Examples of values:



String value: WHERE country = 'India'



Numeric value: WHERE age > 30



String values can be wrapped in single or double quotes. Numeric values are automatically converted when possible.



Aggregation with COUNT()

The engine implements COUNT() as an aggregate function:



Count all filtered rows:



SELECT COUNT(\*) FROM table\_name



SELECT COUNT(\*) FROM table\_name WHERE age > 25



Count non‑null values in a column:



SELECT COUNT(column\_name) FROM table\_name



SELECT COUNT(column\_name) FROM table\_name WHERE country = 'USA'​



The result of a COUNT() query is a single row with a count column.



Execution Logic

The internal execution flow is:



FROM / data loading – The CLI loads the selected CSV file into memory once at startup, using csv.DictReader to build a list of dictionaries.​



WHERE filtering – The engine filters rows according to the parsed condition before any projection or aggregation.​



Aggregation – If the query is a COUNT() query, the engine computes the count over the filtered rows.



SELECT projection – For non‑aggregate queries, the engine projects only the requested columns or all columns when \* is used.



Error Handling

The engine aims to produce clear, user‑friendly error messages:



Invalid SQL syntax (missing SELECT, missing FROM, malformed WHERE) raises informative errors from the parser.​



Selecting or filtering on a column that does not exist in the CSV produces an error indicating the missing column name.​



Unsupported comparison operators in the WHERE clause also result in explicit error messages.



Limitations

Only one table (one CSV file) is used per run; joins are not supported.



Only a single WHERE condition is supported (no AND / OR combinations).



Only COUNT() aggregation is implemented; other aggregate functions (such as SUM, AVG, MIN, MAX) are not available.



The grammar does not support INSERT, UPDATE, DELETE, GROUP BY, ORDER BY, or subqueries.



Sample Usage

Example session with samples/people.csv loaded:



List all rows:



SELECT \* FROM people



Show only names and ages:



SELECT name, age FROM people



Filter by country:



SELECT name FROM people WHERE country = 'India'



Count people older than 25:



SELECT COUNT(\*) FROM people WHERE age > 25



These examples demonstrate the core capabilities of the mini SQL engine: loading CSV data, selecting columns, filtering rows, and performing simple aggregation.

