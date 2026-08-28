from pymysql import Connection

#创建数据库连接函数
def connect_database():

    # 获取到MySQL数据库的链接对象
    conn = Connection(
        host='localhost',
        port=3306,
        user='root',
        password='yourpassword',
        autocommit=True
    )

    return conn

#创建查询知识库函数
def search_knowledge(keyword):
    #创建空列表存储多个相关知识
    response_list = []
    cursor = None
    conn = None

    try:
        # 获取游标对象
        conn = connect_database()
        cursor = conn.cursor()
        conn.select_db("python_knowledge")

        # 执行查询功能
        sql = f"select point, english_term, content from knowledge where keywords like '%{keyword}%'"
        cursor.execute(sql)

        results = cursor.fetchall()
        if results:
            for r in results:  # 一次查询可能匹配多个相关知识
                response_list.append(f"知识点是{r[0]},它的英文是{r[1]},它的主要语法是{r[2]}")
            return response_list
        else:
            return ["未找到相关知识！"]

    #及时关闭连接，防止多次连接程序报错
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == '__main__':
    print(search_knowledge(input("请输入您的问题：")))
