import requests
import pandas as pd

# ===== Build DataFrame from OCR'd PDF images =====
data = [
    [1001, 'C001', '1/5/2024',  'Laptop',      'Electronics', 2, 50000, 'North', 'Delivered'],
    [1002, 'C002', '1/7/2024',  'Smartphone',  'Electronics', 1, 30000, 'South', 'Delivered'],
    [1003, 'C001', '1/10/2024', 'Tablet',      'Electronics', 3, 20000, 'East',  'Pending'],
    [1004, 'C003', '2/2/2024',  'Desk',        'Furniture',   1, 15000, 'West',  'Delivered'],
    [1005, 'C004', '2/5/2024',  'Chair',       'Furniture',   4, 5000,  'North', 'Delivered'],
    [1006, 'C002', '2/7/2024',  'Monitor',     'Electronics', 2, 12000, 'South', 'Cancelled'],
    [1007, 'C005', '3/1/2024',  'Laptop',      'Electronics', 1, 52000, 'East',  'Delivered'],
    [1008, 'C004', '3/5/2024',  'Sofa',        'Furniture',   1, 35000, 'West',  'Delivered'],
    [1009, 'C003', '3/10/2024', 'Tablet',      'Electronics', 2, 22000, 'North', 'Pending'],
    [1010, 'C005', '3/15/2024', 'Smartphone',  'Electronics', 3, 31000, 'South', 'Delivered'],
    # Page 2
    [1011, 'C006', '4/1/2024',  'Headphones',  'Electronics', 5, 4000,  'North', 'Delivered'],
    [1012, 'C007', '4/2/2024',  'Chair',       'Furniture',   6, 6000,  'East',  'Cancelled'],
    [1013, 'C008', '4/5/2024',  'Smartwatch',  'Electronics', 2, 15000, 'South', 'Delivered'],
    [1014, 'C009', '4/7/2024',  'Laptop',      'Electronics', 1, 55000, 'West',  'Delivered'],
    [1015, 'C010', '4/9/2024',  'Desk',        'Furniture',   3, 14000, 'North', 'Delivered'],
    [1016, 'C011', '4/11/2024', 'Tablet',      'Electronics', 4, 21000, 'East',  'Pending'],
    [1017, 'C012', '5/1/2024',  'Smartphone',  'Electronics', 2, 32000, 'North', 'Delivered'],
    [1018, 'C013', '5/3/2024',  'Sofa',        'Furniture',   1, 36000, 'South', 'Delivered'],
    [1019, 'C014', '5/5/2024',  'Monitor',     'Electronics', 3, 12500, 'West',  'Cancelled'],
    [1020, 'C015', '5/7/2024',  'Laptop',      'Electronics', 1, 53000, 'East',  'Delivered'],
    # Page 3
    [1021, 'C001', '5/9/2024',  'Chair',       'Furniture',   2, 5500,  'North', 'Delivered'],
    [1022, 'C002', '5/12/2024', 'Smartwatch',  'Electronics', 1, 16000, 'South', 'Delivered'],
    [1023, 'C003', '5/15/2024', 'Desk',        'Furniture',   2, 14500, 'East',  'Delivered'],
    [1024, 'C004', '5/17/2024', 'Tablet',      'Electronics', 1, 23000, 'West',  'Pending'],
    [1025, 'C005', '5/20/2024', 'Headphones',  'Electronics', 3, 4200,  'North', 'Delivered'],
    [1026, 'C006', '6/1/2024',  'Smartphone',  'Electronics', 1, 31000, 'South', 'Delivered'],
    [1027, 'C007', '6/3/2024',  'Sofa',        'Furniture',   2, 37000, 'West',  'Delivered'],
    [1028, 'C008', '6/5/2024',  'Laptop',      'Electronics', 2, 54000, 'East',  'Cancelled'],
    [1029, 'C009', '6/7/2024',  'Monitor',     'Electronics', 4, 11800, 'North', 'Delivered'],
    [1030, 'C010', '6/9/2024',  'Tablet',      'Electronics', 2, 22500, 'South', 'Delivered'],
    # Page 4
    [1031, 'C011', '6/11/2024', 'Chair',       'Furniture',   5, 5800,  'East',  'Delivered'],
    [1032, 'C012', '6/13/2024', 'Smartwatch',  'Electronics', 3, 15500, 'West',  'Delivered'],
    [1033, 'C013', '6/15/2024', 'Desk',        'Furniture',   1, 15000, 'North', 'Pending'],
    [1034, 'C014', '6/17/2024', 'Headphones',  'Electronics', 6, 3900,  'South', 'Delivered'],
    [1035, 'C015', '6/19/2024', 'Laptop',      'Electronics', 1, 51000, 'East',  'Delivered'],
    [1036, 'C001', '7/1/2024',  'Tablet',      'Electronics', 3, 21500, 'North', 'Delivered'],
    [1037, 'C002', '7/3/2024',  'Sofa',        'Furniture',   1, 34000, 'West',  'Delivered'],
    [1038, 'C003', '7/5/2024',  'Smartphone',  'Electronics', 2, 30500, 'South', 'Cancelled'],
    [1039, 'C004', '7/7/2024',  'Desk',        'Furniture',   2, 15200, 'East',  'Delivered'],
    [1040, 'C005', '7/9/2024',  'Monitor',     'Electronics', 3, 13000, 'North', 'Delivered'],
    # Page 5
    [1041, 'C006', '7/11/2024', 'Laptop',      'Electronics', 2, 52500, 'South', 'Delivered'],
    [1042, 'C007', '7/13/2024', 'Chair',       'Furniture',   4, 5900,  'West',  'Delivered'],
    [1043, 'C008', '7/15/2024', 'Tablet',      'Electronics', 2, 24000, 'East',  'Pending'],
    [1044, 'C009', '7/17/2024', 'Headphones',  'Electronics', 5, 4100,  'North', 'Delivered'],
    [1045, 'C010', '7/19/2024', 'Smartwatch',  'Electronics', 1, 16200, 'South', 'Delivered'],
    [1046, 'C011', '7/21/2024', 'Sofa',        'Furniture',   2, 35500, 'West',  'Delivered'],
    [1047, 'C012', '7/23/2024', 'Laptop',      'Electronics', 1, 50500, 'East',  'Delivered'],
    [1048, 'C013', '7/25/2024', 'Tablet',      'Electronics', 3, 21000, 'North', 'Cancelled'],
    [1049, 'C014', '7/27/2024', 'Monitor',     'Electronics', 2, 12500, 'South', 'Delivered'],
]

columns = ['order_id', 'customer_id', 'order_date', 'product', 'category', 'quantity', 'price_per_unit', 'region', 'order_status']
df = pd.DataFrame(data, columns=columns)

df['order_date'] = pd.to_datetime(df['order_date'], format='%m/%d/%Y')
df['total_sales'] = df['quantity'] * df['price_per_unit']

print(f"DataFrame shape: {df.shape}")
print(df.to_string())

# ===== Q1 =====
delivered = df[df['order_status'] == 'Delivered']
electronics_north = delivered[(delivered['category'] == 'Electronics') & (delivered['region'] == 'North')]['total_sales'].sum()
furniture_south = delivered[(delivered['category'] == 'Furniture') & (delivered['region'] == 'South')]['total_sales'].sum()
q1 = int(electronics_north - furniture_south)
print(f"\nElectronics North (Delivered): {electronics_north}")
print(f"Furniture South (Delivered): {furniture_south}")
print(f"q1 = {q1}")

# ===== Q2 =====
q2 = int(df[df['customer_id'] == 'C001'].shape[0])
print(f"q2 = {q2}")

# ===== Q3 =====
electronics = df[df['category'] == 'Electronics']
q3 = str(electronics.loc[electronics['price_per_unit'].idxmax(), 'product'])
print(f"q3 = {q3}")

# ===== Q4 =====
may_2024 = df[(df['order_date'].dt.month == 5) & (df['order_date'].dt.year == 2024)]
print(f"\nMay 2024 orders:\n{may_2024[['order_id','product','quantity']]}")
q4 = round(float(may_2024['quantity'].mean()), 2)
print(f"q4 = {q4}")

# ===== Q5 =====
def q5_function(nums, k):
    prefix_sum = 0
    prefix_map = {}
    answer = 0
    for i in range(len(nums)):
        prefix_sum += nums[i]
        if prefix_sum == k:
            answer = i + 1
        if (prefix_sum - k) in prefix_map:
            answer = max(answer, i - prefix_map[prefix_sum - k])
        if prefix_sum not in prefix_map:
            prefix_map[prefix_sum] = i
    return answer

print(f"\nq5 test1: {q5_function([1,-1,5,-2,3],3)} (exp 4)")
print(f"q5 test2: {q5_function([-2,-1,2,1],1)} (exp 2)")
print(f"q5 test3: {q5_function([1,2,3,-3,4],3)} (exp 2)")
print(f"q5 test4: {q5_function([5,-1,2,3,-2,2],4)} (exp 2)")
q5 = q5_function([1 if i*i==0 or (i-(7-1))**2==0 else 0 for i in range(7)], k=2)
print(f"q5 = {q5} (exp 7)")

# ===== Q6-Q10 =====
q6 = "ME"
q7 = "Charlie"
q8 = "IT"
q9 = 832
q10 = 2

# ===== PRINT ALL =====
print("\n" + "="*60)
print("FINAL ANSWERS:")
print(f"q1={q1}, q2={q2}, q3={q3}, q4={q4}, q5={q5}")
print(f"q6={q6}, q7={q7}, q8={q8}, q9={q9}, q10={q10}")

# ===== SUBMIT =====
reg_no = "0827CI243D11"
name = "Tanish Gupta"
email_id = "tanishgupta241293@acropolis.in"

python_ans = {'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4, 'q5': q5}
data_answers = {"q6": q6, 'q7': q7, 'q8': q8, 'q9': q9, 'q10': q10}

url = "https://bfhldevapigw.healthrx.co.in/memgraph-visualization/get_linkage"
headers = {"Content-Type": "application/json", "Accept": "application/json"}
submission_payload = {
    "reg_no": str(reg_no),
    "name": str(name),
    "email_id": str(email_id),
    "answer_1": str(python_ans),
    "answer_2": str(data_answers)
}

print(f"\nSubmitting: {submission_payload}")
resp = requests.post(url, headers=headers, json=submission_payload)
print(f"Status: {resp.status_code}")
try:
    print(f"Response: {resp.json()}")
except:
    print(f"Response: {resp.text}")
