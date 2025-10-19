import json
import csv

def csv_to_json(str_csv, delimiter=',', line_delimiter='\n'):
    lines = str_csv.strip().split(line_delimiter)
    reader = csv.DictReader(lines, delimiter=delimiter)
    data = [row for row in reader]
    json_str = json.dumps(data, indent=4, ensure_ascii=False)
    print(json_str)

test_csv = """name,age,city
Alice,30,New York
Peter,25,Los Angeles
Charlz,35,Chicago"""

csv_to_json(test_csv)