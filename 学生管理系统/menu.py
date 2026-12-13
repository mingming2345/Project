from studenttest import add_student,select_id,delete_student,update_student,query_all,export_to_excel


def menu():
    """主菜单"""
    while True:
        print("\n====学生管理系统=====")
        print("1. 添加学生")
        print("2. 查询全部")
        print("3. 按学号查询")
        print("4. 修改学生")
        print("5. 删除学生")
        print("6. 导出Excel")
        print("0. 退出")
        choice=input("选择功能：")
        if choice == "1":
            add_student()
        elif choice == "2":
            query_all()
        elif choice == "3":
            select_id()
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
            print("❌ 输入错误，请重新选择")
if __name__ == "__main__":
    menu()