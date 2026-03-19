Overview
This project is an implementation of Dijkstra's Algorithm (Uniform-Cost Search) to find the shortest road distance from a single source city to all other cities within a provided Indian cities dataset. 

It uses an Open Source dataset from kaggle that contains all the cities in India and all the roads and their distances from which helps in building an undirected graph to efficently calcualte the shorest paths using a priority queue.

## Prerequisites
* **Python 3.x** installed on your system.
* No external Python libraries (like `pandas` or `numpy`) are required. The script uses only Python's built-in modules (`csv`, `heapq`, `collections`).

The script requires the **Indian Cities Distance Dataset**, which is available on Kaggle.

1. Download the dataset as a CSV file.
2. Ensure the file is named exactly `indian-cities-dataset.csv`.
3. Place the CSV file in the **exact same directory** as the Python script.

*Dataset format expectation:*
The CSV must have at least three columns: `Origin`, `Destination`, and `Distance` (in kilometers). The script automatically skips the header row.

## How to Run
1. Open your terminal or PowerShell.
2. Navigate to the directory where `dijkstra.py` and `indian-cities-dataset.csv` are saved.
   ```bash
   cd path/to/your/folder