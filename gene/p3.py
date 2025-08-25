import CSV

def custom_csv_row_reader(file_path):
    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        
        for row in reader:
            if any("END" in cell for cell in row):
                print("Keyword 'END' found. Stopping reader.")
                break
            # Lazy clean: strip whitespace from each cell when accessed
            yield [cell.strip() for cell in row]
