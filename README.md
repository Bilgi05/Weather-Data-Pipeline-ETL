# Weather Data Pipeline (ETL)

A robust Python-based Data Engineering project that automates the extraction, transformation, and storage of real-time weather data.

##  Project Overview
This project demonstrates a classic **ETL (Extract, Transform, Load)** workflow. It fetches raw weather information from a REST API, processes it into a structured format using Pandas, and ensures data persistence by saving it to both a relational database and a flat-file backup.

##  Tech Stack
- **Language:** Python 3.12
- **Libraries:** Pandas, Requests, SQLite3
- **Data Source:** OpenWeatherMap API
- **Storage:** SQLite (.db) & CSV

##  How It Works
1. **Extract:** Sends an authorized request to the OpenWeather API to retrieve live weather data in JSON format.
2. **Transform:** Uses **Pandas** to clean the data, handle missing values, and convert units (Celsius, m/s).
3. **Load:** Automatically appends the processed record to `weather_data.db` and updates `weather_history.csv`.

##  Key Engineering Features
- **Error Handling:** Includes try-except blocks to manage API timeouts and connection issues.
- **Data Integrity:** Ensures structured logging with timestamps for every entry.
- **Environment Management:** Uses `.gitignore` to keep sensitive API keys and virtual environments out of the repository.

---
