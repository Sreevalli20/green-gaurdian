import sqlite3, os, sys
DB='voucher_demo/data.db'
def init_db():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT,points INTEGER)')
    c.execute('CREATE TABLE IF NOT EXISTS vouchers(id INTEGER PRIMARY KEY,title TEXT,cost INTEGER,redeemed INTEGER)')
    conn.commit(); conn.close()
def add_user(name):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute("INSERT INTO users(name,points) VALUES (?,?)",(name,0))
    conn.commit(); conn.close()
def list_users():
    conn=sqlite3.connect(DB); c=conn.cursor()
    for r in c.execute("SELECT id,name,points FROM users"): print(r)
    conn.close()
def add_points(uid,pts):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute("UPDATE users SET points=points+? WHERE id=?",(pts,uid))
    conn.commit(); conn.close()
def add_voucher(title,cost):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute("INSERT INTO vouchers(title,cost,redeemed) VALUES (?,?,0)",(title,cost))
    conn.commit(); conn.close()
def redeem(uid,vid):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute("SELECT points FROM users WHERE id=?",(uid,)); row=c.fetchone()
    if not row: print("User not found"); return
    c.execute("SELECT cost,redeemed FROM vouchers WHERE id=?",(vid,)); v=c.fetchone()
    if not v: print("Voucher not found"); return
    if v[1]: print("Voucher already redeemed"); return
    if row[0]<v[0]: print("Not enough points"); return
    c.execute("UPDATE users SET points=points-? WHERE id=?",(v[0],uid))
    c.execute("UPDATE vouchers SET redeemed=1 WHERE id=?",(vid,))
    conn.commit(); conn.close()
    print("Redeemed voucher",vid)
if __name__=='__main__':
    if len(sys.argv)<2: print("Commands: init, adduser <name>, listusers, addpoints <uid> <pts>, addvoucher <title> <cost>, redeem <uid> <vid>"); sys.exit(0)
    cmd=sys.argv[1]; init_db()
    if cmd=='init': print("DB initialized")
    elif cmd=='adduser': add_user(sys.argv[2]); print("User added")
    elif cmd=='listusers': list_users()
    elif cmd=='addpoints': add_points(int(sys.argv[2]),int(sys.argv[3])); print("Points added")
    elif cmd=='addvoucher': add_voucher(sys.argv[2],int(sys.argv[3])); print("Voucher added")
    elif cmd=='redeem': redeem(int(sys.argv[2]),int(sys.argv[3]))
