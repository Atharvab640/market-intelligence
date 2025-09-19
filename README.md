Market Intelligence System  

Project Overview  
This project is a Python-based system designed to collect, process, and analyze real-time market intelligence data from Twitter/X.  
It focuses on extracting insights from tweets discussing the Indian stock market, using hashtags  
like #nifty50, #sensex, #intraday, and #banknifty. The system is optimized for scalability, efficiency, and maintainability.  

Features  
- Data Collection: Scrapes tweets using snscrape and extracts relevant fields such as username, timestamp, content, and engagement metrics.  
- Data Processing: Cleans and normalizes the data, removes duplicates, and handles special characters.  
- Analysis & Insights: Converts textual data into numerical signals using TF-IDF and visualizes aggregated signals.  
- Performance Optimization: Implements concurrent processing and memory-efficient techniques for large datasets.  
- Storage: Stores data in Parquet format for efficient storage and retrieval.  

Project Structure  
market-intelligence/  
│  
├── data/  
│   ├── raw/              # Raw scraped data  
│   └── processed/        # Cleaned and processed data  
│  
├── src/  
│   ├── data_collection.py   # Script for scraping tweets  
│   ├── data_processing.py   # Script for cleaning and normalizing data  
│   ├── analysis.py          # Script for analysis and visualization  
│   └── utils.py             # Utility functions  
│  
├── logs/  
│   └── app.log              # Log file  
│  
├── requirements.txt         # Python dependencies  
└── README.md                # Project documentation  

Setup Instructions  

Prerequisites  
Python 3.8 till 3.11.0
pip (Python package manager)  

Installation  
Clone the repository:  
git clone https://github.com/Atharvab640/market-intelligence.git  
cd market-intelligence  

Install dependencies:  
pip install -r requirements.txt  

Usage  

1. Data Collection  
Run the data_collection.py script to scrape tweets:  
python src/data_collection.py  

2. Data Processing  
Clean and normalize the data:  
python src/data_processing.py  
The cleaned data will be saved in data/processed/cleaned_tweets.parquet.  

3. Analysis & Insights  
Generate signals and visualize the data:  
python src/analysis.py  

Deliverables  
- Codebase: Complete and modular Python scripts.  
- Sample Data: Raw and processed data in the data/ folder.  
- Logs: Application logs in the logs/ folder.  
- Documentation: This README.md file and inline code comments.  

Dependencies  
The project uses the following Python libraries:  
pandas  
snscrape  
scikit-learn  
matplotlib  
pyarrow  

Logging  
Logs are stored in logs/app.log to track the system's execution and debug issues.  

License  
This project is for educational purposes and is not licensed for commercial use.