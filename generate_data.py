import pandas as pd

data = {
    'Name': ['Ram Bahadur', 'Shyam Thapa', 'Sita Kumari', 'Hari Prasad', 'Gita Devi'],
    'Phone': ['9841123456', '9851122334', '9861133445', '9801144556', '9811155667'],
    'Nagrita': ['1234-5678', '4321-8765', '1122-3344', '5566-7788', '9988-7766'],
    'Address': ['Kathmandu', 'Pokhara', 'Lalitpur', 'Butwal', 'Biratnagar']
}

df = pd.DataFrame(data)
df.to_excel('criminal_records.xlsx', index=False)
print("criminal_records.xlsx created successfully")
