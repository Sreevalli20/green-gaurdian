import sys, os, sqlite3, datetime
LABELS = {'organic':['apple','banana'],'recyclable':['bottle','paper'],'hazardous':['battery'],'other':[]}

def classify_by_filename(path):
    name = os.path.basename(path).lower()
    for label, keys in LABELS.items():
        for k in keys:
            if k in name:
                return label, 0.95
    return 'other', 0.6

def store_record(db='voucher_demo/data.db', image_path='', label='', conf=0.0, points=0):
    os.makedirs(os.path.dirname(db), exist_ok=True)
    conn = sqlite3.connect(db)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS waste_records
                 (id INTEGER PRIMARY KEY, image TEXT, label TEXT, confidence REAL, points INTEGER, ts TEXT)''')
    c.execute("INSERT INTO waste_records(image,label,confidence,points,ts) VALUES (?,?,?,?,?)",
              (image_path,label,conf,points,datetime.datetime.now().isoformat()))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    if len(sys.argv)<2:
        print("Usage: python mock_infer.py <image_path>"); sys.exit(1)
    img=sys.argv[1]; label,conf=classify_by_filename(img); points=5 if label in ('recyclable','organic') else 1
    print(f"Image: {img}\nPredicted: {label} (conf={conf})\nPoints: {points}")
    store_record(image_path=img,label=label,conf=conf,points=points)
    print("Record saved to voucher_demo/data.db")
