import pymysql
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

# ========== 数据库配置，改成你自己的 ==========
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "你的mysql密码",
    "database": "student_db",
    "charset": "utf8mb4"
}

def get_conn():
    """获取数据库连接"""
    conn = pymysql.connect(**DB_CONFIG)
    return conn

def add_student():
    """添加学生"""
    sid = input("请输入学号：").strip()
    name = input("请输入姓名：").strip()
    age = input("请输入年龄：").strip()
    score = input("请输入成绩：").strip()

    conn = get_conn()
    cur = conn.cursor()
    try:
        sql = "INSERT INTO student_info(id,name,age,score) VALUES (%s,%s,%s,%s)"
        cur.execute(sql, (sid, name, age, score))
        conn.commit()
        print("添加成功！")
    except pymysql.err.IntegrityError:
        print("学号重复！")
    except Exception as e:
        print("添加失败：", e)
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def query_all():
    """查询全部学生"""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM student_info")
    rows = cur.fetchall()
    print("\n===== 学生列表 =====")
    print(f"{'学号':<10}{'姓名':<8}{'年龄':<6}{'成绩':<6}")
    for r in rows:
        print(f"{r[0]:<10}{r[1]:<8}{r[2]:<6}{r[3]:<6}")
    cur.close()
    conn.close()
    return rows

def query_by_id():
    """按学号查询"""
    sid = input("输入要查询的学号：").strip()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM student_info WHERE id=%s", (sid,))
    row = cur.fetchone()
    if row:
        print(f"学号:{row[0]} 姓名:{row[1]} 年龄:{row[2]} 成绩:{row[3]}")
    else:
        print("没有找到该学生")
    cur.close()
    conn.close()

def update_student():
    """修改学生信息"""
    sid = input("输入要修改的学号：").strip()
    new_name = input("新姓名：").strip()
    new_age = input("新年龄：").strip()
    new_score = input("新成绩：").strip()
    conn = get_conn()
    cur = conn.cursor()
    sql = "UPDATE student_info SET name=%s,age=%s,score=%s WHERE id=%s"
    cur.execute(sql, (new_name, new_age, new_score, sid))
    conn.commit()
    if cur.rowcount > 0:
        print("修改成功")
    else:
        print("不存在该学号")
    cur.close()
    conn.close()

def delete_student():
    """删除学生"""
    sid = input("输入要删除的学号：").strip()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM student_info WHERE id=%s", (sid,))
    conn.commit()
    if cur.rowcount > 0:
        print("✅ 删除成功")
    else:
        print("❌ 不存在该学号")
    cur.close()
    conn.close()

def export_to_excel():
    """导出全部数据到 student.xlsx"""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM student_info")
    data = cur.fetchall()
    cur.close()
    conn.close()

    wb = Workbook()
    ws = wb.active
    ws.title = "学生表"
    header = ["学号", "姓名", "年龄", "成绩"]
    ws.append(header)
    for row in data:
        ws.append(list(row))

    # 设置字体样式
    ft = Font(bold=True)
    for cell in ws[1]:
        cell.font = ft
        cell.alignment = Alignment(horizontal="center")
    wb.save("student.xlsx")
    print("已导出 student.xlsx")

def menu():
    while True:
        print("\n===== 学生信息管理系统 =====")
        print("1. 添加学生")
        print("2. 查询全部")
        print("3. 按学号查询")
        print("4. 修改学生")
        print("5. 删除学生")
        print("6. 导出Excel")
        print("0. 退出")
        choice = input("请选择功能：")
        if choice == "1":
            add_student()
        elif choice == "2":
            query_all()
        elif choice == "3":
            query_by_id()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            export_to_excel()
        elif choice == "0":
            print("退出系统")
            break
        else:
            print("输入错误，请重新选择")

if __name__ == "__main__":
    menu()
