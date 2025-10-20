from elasticsearch import Elasticsearch, helpers

def load_to_elasticsearch(data, index_name):
    es = Elasticsearch("http://localhost:9200")
    
    actions = [
        {
            "_index": index_name,
            "_source": record
        }
        for record in data
    ]
    
    helpers.bulk(es, actions)
