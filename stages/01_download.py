import os
import requests

def download_file():
    url = "https://github.com/alexgoga21/LaNaPDB/raw/main/LaNaPDB%20version%201.xlsx"
    local_path = "download/LaNaPDB_version_1.xlsx"
    
    os.makedirs("download", exist_ok=True)
    
    print(f"Downloading from {url}...")
    response = requests.get(url, allow_redirects=True)
    if response.status_code == 200:
        with open(local_path, 'wb') as f:
            f.write(response.content)
        print(f"Downloaded to {local_path}")
    else:
        # Fallback to master if main fails
        url = "https://github.com/alexgoga21/LaNaPDB/raw/master/LaNaPDB%20version%201.xlsx"
        print(f"Retrying with master branch: {url}...")
        response = requests.get(url, allow_redirects=True)
        if response.status_code == 200:
            with open(local_path, 'wb') as f:
                f.write(response.content)
            print(f"Downloaded to {local_path}")
        else:
            raise Exception(f"Failed to download file. Status code: {response.status_code}")

if __name__ == "__main__":
    download_file()
