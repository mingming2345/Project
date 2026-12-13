import pymysql
from numpy.ma.extras import row_stack
from openpyxl import workbook
from openpyxl.styles import Font,Alignment
from openpyxl.utils.units import inch_to_dxa
from openpyxl.workbook import Workbook

#数据库配置
db_config={
    "host":"localhost",
    "port": 3306,
    "user":"root",
    "password":"root",
    "database":"student",
    "charset":"utf8mb4"
}
def get_conn():
    """获取数据库链接"""
    db=pymysql.connect(**db_config)
    return db

#查询所有学生
def query_all():
    """查询所有学生"""
    #先获取连接
    conn=get_conn()

    #创建游标
    cur=conn.cursor()
    #执行查询sql
    cur.execute("select * from student_info")
    rows=cur.fetchall()
    print("\n====学生列表====")
    print(f"{'学号':<10}{'姓名':<10}{'年龄':<6}{'成绩':<6}")
    for r in  rows:
        print(f"{r[0]:<10}{r[1]:<10}{r[2]:<6}{r[3]:<6}")
    cur.close()
    conn.close()
    return rows
def  add_student():
    """添加学生"""
    #1.接受学生信息
    sid=int(input("请输入学号:").strip())
    name=input("请输入姓名：").strip()
    age=int(input("请输入年龄：").strip())
    score=float(input("请输入成绩:").strip())

    #2.获取连接和游标
    conn=get_conn()
    cur=conn.cursor()
    try:
        #3.写插入数据的sql语句 %s是pymysql的占位符
        sql="insert into student_info(id,name,age,score) values (%s,%s,%s,%s)"
        cur.execute(sql,(sid,name,age,score))
        conn.commit()
        print("添加成功")
    except pymysql.err.IntegrityError:
        #主键冲突、学号重复时
        print("学号已存在，添加失败")
    except Exception as e:
        print("添加失败:",e)
        conn.rollback()#添加失败了，回滚到事务开始前
    finally:
        cur.close()
        conn.close()
def select_id():
    """按学号查询学生"""
    sid=int(input("请输入学号:").strip())

    #连接数据库和创建游标
    conn=get_conn()
    cur=conn.cursor()
    #sql语句写入
    sql="select * from student_info where id=%s"
    cur.execute(sql,(sid,))
    #输出一条语句
    row=cur.fetchone()
    if row:#如果row接收到数据
        print(f"学号:{row[0]} 姓名：{row[1]} 年龄:{row[2]} 成绩:{row[3]}")
    else:
        print("没有找到该学生")
    cur.close()
    conn.close()


def update_student():
    """修改学生信息"""
    sid=int(input("请输入你要修改的学生学号:").strip())
    new_name=input("请输入新名字：").strip()
    new_age=int(input("请输入新的年龄：").strip())
    new_score=float(input("请输入新的成绩：").strip())
    #连接数据库和创建游标
    conn=get_conn()
    cur=conn.cursor()
    #写入sql语句
    sql="update student_info set name=%s,age=%s,score=%s where id=%s"
    cur.execute(sql,(new_name,new_age,new_score,sid))
    conn.commit()
    if cur.rowcount>0:
        print("修改成功")
    else:
        print("不存在该学号")
    cur.close()
    conn.close()
def delete_student():
    sid=int(input("请输入你要删除的学生id").strip())
    #连接数据库和创建游标
    conn=get_conn()
    cur=conn.cursor()
    #写入sql
    sql="delete from student_info where id=%s"
    cur.execute(sql,(sid,))
    conn.commit()
    row=cur.fetchone()
    if cur.rowcount>0:
        print("删除成功")
    else:
        print("删除失败")
    cur.close()
    conn.close()
def export_to_excel():
    """导出全部数据到student.xlsx"""
    #1.先查询出全部数据
    data=query_all()
    #2.创建学生表
    wb=Workbook()
    ws=wb.active
    ws.title="学生表"
    #3.写入表头
    header=["学号","姓名","年龄","成绩"]
    ws.append(header)
    #4.循环写入每一行数据
    for row in data:
        ws.append(list(row))
    #5.设置表头样式：加粗并居中
    ft=Font(bold=True)
    for cell in ws[1]:
        cell.font=ft
        cell.alignment=Alignment(horizontal="center")
    #6.保存文件
    wb.save("student.xlsx")
    print("已导出student.xlsx")

#测试
if __name__ == '__main__':
    # query_all()
    # select_id()
    # add_student()
    # update_student()
    # delete_student()
    export_to_excel()
