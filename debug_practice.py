import pandas as pd

def process_data():
    data = {
        'Menu': ['Coffee', 'Tea', 'Juice'],
        'Price': [4000, 3500, 5000]
    }
    
    df = pd.DataFrame(data)
    print("--- 원본 데이터 ---")
    print(df)
    
    total_price = df['Price'].sum()
    
    print("전체 가격 합계: " + total_price)

if __name__ == "__main__":
    process_data()