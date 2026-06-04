import pandas as pd
import os

def process_data():
    # এখানে আমরা ডেটা ফেচিং বা লোডিং লজিক লিখব
    data = {"name": ["Bot1", "Bot2"], "status": ["active", "idle"]}
    df = pd.DataFrame(data)
    
    # ডেটা ফিল্টারিং লজিক (যা আমরা প্র্যাকটিস করেছি)
    active_df = df[df['status'] == 'active']
    
    # সেভ করার আগে ডিরেক্টরি চেক
    if not os.path.exists('data'):
        os.makedirs('data')
        
    active_df.to_csv('data/active_bots.csv', index=False)
    print("Data processed and saved successfully!")

if __name__ == "__main__":
    process_data()
