import csv
import heapq
from collections import defaultdict

def load_graph_from_csv(filepath):
    """Reads the CSV file and builds an undirected graph."""
    graph = defaultdict(dict)
    
    try:
        with open(filepath, mode='r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            next(csv_reader) # Skip the header row
            
            for row in csv_reader:
                if len(row) >= 3:
                    origin = row[0].strip()
                    destination = row[1].strip()
                    distance = int(row[2].strip())
                    
                    # Bidirectional edges
                    graph[origin][destination] = distance
                    graph[destination][origin] = distance
                    
    except Exception as e:
        print(f"Error loading file: {e}")
        return None
        
    return graph

def dijkstra(graph, start_city):
    """Calculates the shortest paths from start_city to all other cities."""
    distances = {city: float('inf') for city in graph}
    distances[start_city] = 0
    
    # Priority queue: holds tuples of (distance, city)
    pq = [(0, start_city)]
    
    while pq:
        current_distance, current_city = heapq.heappop(pq)
        
        if current_distance > distances[current_city]:
            continue
            
        for neighbor, weight in graph[current_city].items():
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
                
    return distances

def print_all_distances(distances, start_city):
    """Prints the distances to all cities in the graph."""
    print(f"\nShortest road distances from {start_city} to ALL cities:")
    print("-" * 45)
    print(f"{'Destination City':<25} | {'Distance (km)':<15}")
    print("-" * 45)
    
    # Sort alphabetically by city name for a clean output
    sorted_distances = sorted(distances.items(), key=lambda item: item[0])
    
    for city, dist in sorted_distances:
        # Don't print the starting city's distance to itself
        if city == start_city:
            continue
            
        dist_str = str(dist) if dist != float('inf') else "Unreachable"
        print(f"{city:<25} | {dist_str:<15}")

if __name__ == "__main__":
    csv_filename = "indian-cities-dataset.csv" 
    india_graph = load_graph_from_csv(csv_filename)
    
    if india_graph:
        print(f"Dataset loaded successfully. ({len(india_graph)} cities available)\n")
        
        # Ask the user for the starting city
        root_node = input("Enter the source city(PLEASE ENTER THE CORRECT SPELLING" \
        "): ").strip().title()
        
        if root_node in india_graph:
            distances = dijkstra(india_graph, root_node)
            print_all_distances(distances, root_node)
        else:
            print(f"\nError: '{root_node}' not found in the dataset.")
            print("Please check your spelling and try again.")