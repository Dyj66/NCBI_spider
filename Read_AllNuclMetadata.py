def read_allNuclMetadata_accession():
    # Replace 'file_path' with the actual path to your CSV file
    file_path = '/Users/dyj/Desktop/组/2-VirusDB/5-AllNuclMetadata/AllNuclMetadata.csv'
    # file_path = '/home/ecs-user/flaskenv/virusdb_need_data/AllNuclMetadata.csv'
    with open(file_path, 'r') as csvfile:
        next(csvfile)
        for line in csvfile:
            # Assuming columns are separated by commas (','), change delimiter if needed
            NCBI_ID = line.strip().split(',')[0]  # Assuming the first column is at index 0
            yield NCBI_ID
