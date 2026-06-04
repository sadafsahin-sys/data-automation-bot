import requests
import pandas as pd
import datetime

# --- Python Knowledge Bite #1: Error Handling ---
# প্রোডাকশন কোডে সবসময় 'try-except' ব্লক ব্যবহার করতে হয়। 
# এতে প্রোগ্রাম ক্র্যাশ করে না, বরং এরর হ্যান্ডেল করা যায়।

def fetch_and_save_data():
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # এরর থাকলে Exception তৈরি করবে
        
        data = response.json()
        df = pd.DataFrame(data)
        
        filename = f"report_{datetime.date.today()}.csv"
        df.to_csv(filename, index=False)
        print(f"Success! Data saved to {filename}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    fetch_and_save_data()
