import os
from icrawler.builtin import GoogleImageCrawler, BingImageCrawler
from tqdm import tqdm

def download_class(crop, label, query, max_num=75):
    """Download images for a specific crop and label."""
    save_dir = os.path.join('dataset', crop, label)
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    
    # Try Bing as it often has fewer CAPTCHAs than Google for automated scripts
    print(f"--- Downloading for {crop}/{label} using query: '{query}' ---")
    crawler = BingImageCrawler(downloader_threads=4, storage={'root_dir': save_dir})
    crawler.crawl(keyword=query, max_num=max_num)

def main():
    tasks = [
        # Tomato
        ('tomato', 'healthy', 'healthy tomato leaf close up'),
        ('tomato', 'blight', 'tomato leaf late blight disease close up'),
        ('tomato', 'leaf_spot', 'tomato leaf septoria spot disease close up'),
        
        # Potato
        ('potato', 'healthy', 'healthy potato leaf close up'),
        ('potato', 'blight', 'potato leaf blight disease close up'),
        
        # Chilli
        ('chilli', 'healthy', 'healthy chilli leaf close up'),
        ('chilli', 'leaf_curl', 'chilli leaf curl virus disease close up'),
        
        # Maize
        ('maize', 'healthy', 'healthy maize corn leaf close up'),
        ('maize', 'rust', 'maize corn leaf rust disease close up'),
        
        # Tulsi (Increasing count to fix confusion/imbalance)
        ('tulsi', 'healthy', 'healthy tulsi leaf close up basil holy basil', 150),
        ('tulsi', 'fungal', 'tulsi leaf fungal infection disease close up', 150),
    ]
    
    for item in tqdm(tasks, desc="Overall Progress"):
        if len(item) == 4:
            crop, label, query, num = item
            download_class(crop, label, query, max_num=num)
        else:
            crop, label, query = item
            download_class(crop, label, query, max_num=100)

if __name__ == '__main__':
    main()
