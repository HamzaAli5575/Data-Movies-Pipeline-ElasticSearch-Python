from pipeline.extract import extract_data
from pipeline.transform import transform_data
from pipeline.load import load_to_elasticsearch

def main():
    # 1. Extract
    raw_data = extract_data("data/movies.csv")
    print(f"Extracted {len(raw_data)} records")

    # 2. Transform
    clean_data = transform_data(raw_data)
    print("Data cleaned and transformed")

    # 3. Load
    load_to_elasticsearch(clean_data, index_name="movies")
    print("Data successfully loaded into Elasticsearch")

if __name__ == "__main__":
    main()
