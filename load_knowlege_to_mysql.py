from pymysql import Connection

#获取到MySQL数据库的链接对象
conn = Connection(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = 'wang1120',
    autocommit = True
)

#获取游标对象
cursor = conn.cursor()

#创建数据库
cursor.execute("create database if not exists python_knowledge charset utf8")
conn.select_db("python_knowledge")

#创建表
cursor.execute("""
    create table if not exists knowledge(
        id int primary key auto_increment,
        point varchar(50),
        english_term varchar(100),
        category varchar(50),
        content text,
        keywords varchar(200)
    )
""")

#加入知识点

cursor.execute("""
INSERT INTO knowledge
(point, english_term, category, content, keywords)
VALUES

(
'字面量',
'Literal',
'基础语法',
'字面量：被写在代码中的固定值。字面量表示程序中直接出现的固定数据，例如数字、字符串等。',
'字面量,literal,固定值,value,数据'
),


(
'输出语句',
'print statement',
'基础语法',
'print()用于向控制台输出内容。print()内部多个内容之间可以使用逗号分隔。',
'print,输出,打印,print函数,控制台'
),


(
'注释',
'Comment',
'基础语法',
'注释是代码中的说明文字，不会被程序执行。Python中使用#表示单行注释，使用三个双引号包裹内容表示多行注释。',
'注释,comment,#,单行注释,多行注释'
),


(
'变量',
'Variable',
'基础语法',
'变量用于保存数据。Python中变量定义格式为：变量名=变量值。变量名可以指向不同类型的数据。',
'变量,variable,赋值,变量名,value'
),


(
'数据类型',
'Data Type',
'基础语法',
'type()函数用于查看数据的数据类型。Python常见数据类型包括整数、浮点数、字符串等。',
'数据类型,type,int,float,str,data type'
),


(
'类型转换',
'Type Conversion',
'基础语法',
'类型转换可以使用int()、float()、str()完成。转换后返回的是转换类型后的数据。任何数据类型通常都可以转换为字符串，但是字符串转换为数字需要满足格式要求。浮点数转换为整数时会丢失小数部分，也就是精度降低。',
'类型转换,type conversion,int,float,str,精度,小数'
),


(
'标识符',
'Identifier',
'基础语法',
'标识符是用户为变量、类、方法等编写的名字。命名规则包括：内容限定，只能使用字母、数字、下划线；大小写敏感；不能使用Python关键字。命名规范建议做到见名知意，多个单词使用下划线分隔，并且英文字母小写。',
'标识符,identifier,变量名,类名,方法名,命名规则,关键字'
),


(
'运算符',
'Operator',
'基础语法',
'运算符用于完成数据之间的计算和比较操作。Python中常见运算符包括算术运算符、比较运算符等。',
'运算符,operator,+,-,*,/,比较运算'
),


(
'字符串',
'String',
'基础语法',
'字符串是Python中表示文本的数据类型。字符串可以使用单引号、双引号或三引号定义。字符串之间可以使用+进行拼接。字符串本身属于不可修改的数据类型。',
'字符串,string,str,文本,拼接,单引号,双引号'
),


(
'字符串格式化',
'String Formatting',
'基础语法',
'字符串格式化用于将变量内容加入字符串中。常见方式包括百分号格式化，例如%s表示字符串占位，%d表示整数占位，%f表示浮点数占位。多个占位符需要使用括号传入多个变量。格式化快速写法为f"内容{变量}"。',
'字符串格式化,format,%s,%d,%f,f字符串,f-string'
),


(
'字符串格式化精度控制',
'String Precision Formatting',
'基础语法',
'字符串格式化中可以通过m.n控制宽度和精度。m表示宽度，当m大于数据本身宽度时会在前面补空格，小于数据宽度时不会生效。n表示精度，浮点数精度遵循四舍五入。',
'精度,宽度,m.n,float,f格式化,四舍五入'
),


(
'输入语句',
'input statement',
'基础语法',
'input()用于获取用户输入内容。input()可以使用变量接收输入结果，但是无论用户输入什么内容，input获取到的数据类型始终是字符串类型。',
'input,输入,input函数,字符串,str,用户输入'
),
    

(
'布尔类型',
'Boolean Type',
'条件判断',
'布尔类型是Python中的一种数据类型，只有True和False两个值。布尔类型通常用于判断条件是否成立。比较运算符的结果也是布尔类型。',
'布尔,bool,boolean,True,False,真假,判断结果'
),


(
'判断语句',
'Conditional Statement',
'条件判断',
'判断语句用于根据条件是否成立决定程序执行不同的代码。Python中使用if语句实现条件判断，判断条件的结果必须是布尔类型。',
'判断语句,conditional statement,if,条件,bool'
),


(
'if语句',
'if statement',
'条件判断',
'if语句的基本格式为：if 判断条件: 执行代码。当判断条件结果为True时，执行对应代码；结果为False时，不执行。',
'if,if语句,条件判断,true,false'
),


(
'if else语句',
'if else statement',
'条件判断',
'if else语句用于处理两种情况。当if后的条件成立执行if中的代码，否则执行else中的代码。',
'if else,条件分支,否则,分支判断'
),


(
'if elif else语句',
'if elif else statement',
'条件判断',
'if elif else用于实现多个条件判断。程序会从上到下依次判断条件，满足某个条件后执行对应代码，后面的条件不会继续判断。',
'elif,if elif else,多条件判断,分支'
),


(
'if语句嵌套',
'Nested if Statement',
'条件判断',
'if语句可以在另一个if语句内部使用，称为if嵌套。嵌套判断可以处理更加复杂的条件关系。',
'嵌套if,nested if,条件嵌套'
),


(
'while循环',
'while Loop',
'循环语句',
'while循环根据条件重复执行代码。当while后的条件结果为True时执行循环体，条件变为False时循环结束。',
'while,while循环,循环条件,重复执行'
),


(
'while循环基本语法',
'while Syntax',
'循环语句',
'while循环基本格式：while 条件: 执行语句。循环体需要通过改变条件相关变量避免出现无限循环。',
'while语法,循环格式,无限循环'
),


(
'循环嵌套',
'Nested Loop',
'循环语句',
'循环嵌套指在一个循环内部再次使用循环。常见形式包括for循环嵌套、while循环嵌套以及for和while相互嵌套。',
'循环嵌套,nested loop,for嵌套,while嵌套'
),


(
'print不换行输出',
'Print Without Newline',
'循环语句',
'Python中print()默认输出后会换行。如果希望连续输出不换行，可以在print()中添加end=""参数。',
'print,end,不换行输出,连续输出'
),


(
'制表符',
'Tab Character',
'循环语句',
'制表符使用\\t表示，可以让输出的多行字符串进行对齐，使数据显示更加整齐。',
'制表符,tab,\\t,输出对齐'
),


(
'for循环',
'for Loop',
'循环语句',
'for循环用于遍历序列中的元素。基本格式为：for 临时变量 in 待处理数据集: 执行代码。每次循环会从数据集中取出一个元素赋值给临时变量。',
'for,for循环,遍历,序列,iteration'
),


(
'range函数',
'range Function',
'循环语句',
'range()用于生成数字序列，常用于for循环控制循环次数。range(num)生成从0开始到num-1结束的数字序列，不包含num本身。',
'range,数字序列,循环次数,for range'
),


(
'range多参数形式',
'range Parameters',
'循环语句',
'range()可以传入多个参数。range(num1,num2)表示从num1开始到num2结束但不包含num2。range(num1,num2,step)第三个参数表示步长。',
'range,num1,num2,step,步长'
),


(
'for循环变量作用域',
'for Loop Variable Scope',
'循环语句',
'for循环中的临时变量在循环过程中被使用。如果需要在循环结束后继续访问，可以提前在循环外定义变量。',
'for变量作用域,scope,临时变量'
),


(
'break关键字',
'break Statement',
'循环语句',
'break用于直接结束当前所在的循环。当程序执行到break时，会立即跳出当前循环，不再执行后续循环次数。',
'break,结束循环,跳出循环'
),


(
'continue关键字',
'continue Statement',
'循环语句',
'continue用于结束当前一次循环，直接进入下一次循环。continue不会结束整个循环，只影响它所在的当前循环。',
'continue,跳过本次循环,下一次循环'
),


(
'循环中断关键字作用范围',
'Loop Control Scope',
'循环语句',
'break和continue只作用于它所在的循环。在循环嵌套情况下，内部循环中的break或continue不会直接影响外层循环。',
'break continue,作用范围,嵌套循环'
),


(
'函数',
'Function',
'函数',
'函数是一段可以重复使用的代码。函数的基本定义格式为：def 函数名(传入参数): 函数体，并可以通过return返回结果。',
'函数,function,def,定义函数,函数体'
),

(
'函数调用',
'Function Call',
'函数',
'定义函数后，需要通过函数名()的方式调用函数。调用函数时，可以根据函数定义传入对应的实参。',
'函数调用,function call,调用,函数名'
),

(
'函数参数',
'Function Parameter',
'函数',
'函数参数用于在调用函数时向函数传入数据。定义函数时写的是形参，调用函数时传入的是实参。',
'函数参数,parameter,形参,实参,argument'
),

(
'返回值',
'Return Value',
'函数',
'函数执行完成后，可以使用return将结果返回给调用者。函数体中执行到return后，函数就会结束，后面的代码不会继续执行。',
'返回值,return,return value,函数结果,结束函数'
),

(
'无返回值函数',
'None Return Value',
'函数',
'如果函数没有使用return返回具体结果，那么函数的返回值是None，数据类型是NoneType。',
'None,NoneType,无返回值,函数返回值'
),

(
'None',
'None',
'函数',
'None表示没有内容，可以用于函数没有返回值的情况，也可以用于if语句中。在if判断中，None相当于False，还可以用于声明暂时没有内容的变量。',
'None,NoneType,空值,False,无内容'
),

(
'函数说明文档',
'Function Documentation',
'函数',
'函数可以使用多行注释的形式编写说明文档，用于说明函数的作用和使用方式。',
'函数说明文档,documentation,函数文档,多行注释'
),

(
'函数嵌套调用',
'Nested Function Call',
'函数',
'函数嵌套调用是指在一个函数的函数体当中调用另外一个函数。',
'函数嵌套,嵌套调用,nested function,函数调用'
),

(
'局部变量',
'Local Variable',
'函数',
'局部变量是定义在函数体内部的变量，只在函数体内部生效。',
'局部变量,local variable,作用域,函数变量'
),

(
'全局变量',
'Global Variable',
'函数',
'全局变量是在函数体外定义的变量，在函数体内外都可以生效。',
'全局变量,global variable,作用域,函数外变量'
),

(
'global关键字',
'global Statement',
'函数',
'global关键字可以在函数内部声明变量为全局变量。使用global可以让函数内部修改对应的全局变量。',
'global,global关键字,全局变量,作用域'
),

(
'多返回值',
'Multiple Return Values',
'函数',
'函数可以使用逗号分隔多个返回值，然后在调用函数时使用多个变量接收这些返回值。',
'多返回值,multiple return values,多个返回值,return'
),

(
'位置参数',
'Positional Argument',
'函数',
'位置参数是按照参数定义的位置顺序传入实参。调用函数时，传入参数的位置需要与函数定义中的形参位置对应。',
'位置参数,positional argument,参数顺序,实参'
),

(
'关键字参数',
'Keyword Argument',
'函数',
'关键字参数通过键=值的形式传递参数，也就是在调用函数时使用形参名=实参。位置参数和关键字参数混用时，位置参数必须写在关键字参数之前。',
'关键字参数,keyword argument,关键字传参,参数名'
),

(
'默认参数',
'Default Parameter',
'函数',
'默认参数也叫缺省参数，可以在函数定义时为参数设置默认值。默认参数可以在调用函数时被新的实参覆盖，并且必须放在参数列表的最后。',
'默认参数,缺省参数,default parameter,默认值'
),

(
'不定长位置参数',
'Variable-Length Positional Arguments',
'函数',
'不定长位置参数用于调用函数时不确定会传入多少个参数的情况。在形参前加*args，传入的多个位置参数会合并为一个元组，因此args的类型是元组。',
'*args,args,不定长参数,可变参数,元组'
),

(
'不定长关键字参数',
'Variable-Length Keyword Arguments',
'函数',
'不定长关键字参数用于不确定会传入多少个关键字参数的情况。在形参前加**kwargs，调用时按照key=value的形式传入多个参数，kwargs最终接收的是一个字典。',
'**kwargs,kwargs,不定长参数,关键字参数,字典'
),

(
'匿名函数',
'Anonymous Function',
'函数',
'匿名函数是一种没有名字的函数。函数可以作为参数传递，也就是将代码的执行逻辑传入，而不只是传入数据。',
'匿名函数,anonymous function,函数作为参数,lambda'
),

(
'lambda匿名函数',
'Lambda Function',
'函数',
'lambda用于定义匿名函数。基本语法为：lambda 传入参数:函数体。lambda函数适合只需要一行代码的简单函数，可以简化函数的写法。',
'lambda,lambda函数,匿名函数,一行函数'
),


(
'数据容器',
'Data Container',
'数据容器',
'数据容器是Python中用于存储多个数据元素的数据类型。Python常见的数据容器包括列表(list)、元组(tuple)、字符串(str)、集合(set)、字典(dict)。',
'数据容器,data container,list,tuple,str,set,dict,多个数据'
),

(
'列表',
'List',
'数据容器',
'列表是Python中的一种数据容器，使用[]定义。列表可以存储多个不同类型的数据元素，支持元素嵌套，有序存储，允许重复，并且可以进行修改。',
'列表,list,[],有序,重复,可修改'
),

(
'列表定义',
'List Definition',
'数据容器',
'列表可以通过变量名=[元素1,元素2,...]的方式定义。空列表可以使用变量名=[]或者list()创建。',
'列表定义,list definition,[],list(),空列表'
),

(
'列表索引',
'List Index',
'数据容器',
'列表中的元素可以通过下标索引访问。正向索引从0开始，反向索引从最后一个元素开始为-1。访问嵌套列表时可以连续使用多个下标。',
'列表索引,index,下标,正向索引,反向索引,嵌套列表'
),

(
'列表查询元素',
'List Index Method',
'数据容器',
'列表可以使用index()方法查询指定元素第一次出现的位置。如果元素不存在，会产生异常。',
'index,list.index,列表查询,查找元素'
),

(
'列表修改元素',
'Modify List Element',
'数据容器',
'列表中的元素可以通过列表[下标]=值的方式进行修改。',
'列表修改,修改元素,list modify,下标赋值'
),

(
'列表插入元素',
'Insert List Element',
'数据容器',
'列表可以使用insert(下标,元素)方法，在指定位置插入新的元素。',
'insert,列表插入,指定位置'
),

(
'列表追加元素',
'Append List Element',
'数据容器',
'列表可以使用append()方法，在列表尾部追加一个元素。',
'append,列表追加,尾部添加'
),

(
'列表扩展',
'Extend List',
'数据容器',
'列表可以使用extend()方法，将其他数据容器中的元素逐个追加到列表中，而不是作为一个整体嵌套进去。',
'extend,列表扩展,追加元素,易错点'
),

(
'列表删除元素',
'Remove List Element',
'数据容器',
'列表删除元素有三种方式：del 列表[下标]删除指定位置元素；pop(下标)删除并返回元素；remove(元素)删除第一个匹配的元素。',
'del,pop,remove,列表删除,删除元素'
),

(
'列表清空',
'Clear List',
'数据容器',
'列表可以使用clear()方法删除列表中的所有元素，使列表变为空列表。',
'clear,列表清空,list clear'
),

(
'列表统计元素数量',
'List Count',
'数据容器',
'列表可以使用count(元素)统计指定元素出现的次数。',
'count,列表统计,元素数量'
),

(
'列表长度',
'List Length',
'数据容器',
'len()函数可以统计列表中元素的数量。',
'len,列表长度,元素数量'
),

(
'列表遍历',
'List Traversal',
'数据容器',
'列表可以使用while循环或for循环进行遍历。while循环通常通过下标访问元素，for循环可以直接获取元素。',
'列表遍历,for,while,循环'
),

(
'元组',
'Tuple',
'数据容器',
'元组是Python中的一种数据容器，使用小括号定义。元组一旦创建完成后不能修改，但是如果元组内部嵌套列表，则列表中的元素仍然可以修改。',
'元组,tuple,不可修改,小括号'
),

(
'元组定义',
'Tuple Definition',
'数据容器',
'元组可以通过(元素1,元素2,...)定义。空元组可以使用()或者tuple()创建。当元组只有一个元素时，需要在元素后添加逗号，否则会被识别为其他类型。',
'元组定义,tuple(),单元素元组,逗号'
),

(
'元组索引',
'Tuple Index',
'数据容器',
'元组支持通过下标索引访问元素，也支持嵌套结构访问。',
'tuple index,元组索引,下标'
),

(
'元组查询',
'Tuple Index Method',
'数据容器',
'元组可以使用index()方法查询元素的位置。',
'tuple.index,index,元组查询'
),

(
'元组统计',
'Tuple Count',
'数据容器',
'元组可以使用count()统计指定元素出现次数，使用len()统计元组元素数量。',
'tuple count,count,len,元组统计'
),

(
'字符串索引',
'String Index',
'数据容器',
'字符串属于序列类型，可以通过下标索引访问其中的字符。',
'字符串索引,string index,下标'
),

(
'字符串不可修改',
'String Immutable',
'数据容器',
'字符串中的内容不能直接修改，如果需要改变字符串，需要创建新的字符串。',
'字符串不可修改,immutable,string'
),

(
'字符串index方法',
'String Index Method',
'数据容器',
'字符串可以使用index()方法查找指定字符串第一次出现的位置。',
'字符串,index,string index'
),

(
'字符串replace方法',
'String Replace',
'数据容器',
'字符串replace()方法可以将指定字符串替换成新的字符串，并返回一个新的字符串，原字符串不会改变。',
'replace,字符串替换,string replace'
),

(
'字符串split方法',
'String Split',
'数据容器',
'字符串split()方法可以根据指定分隔符切割字符串，并返回一个列表。',
'split,字符串切割,列表'
),

(
'字符串strip方法',
'String Strip',
'数据容器',
'字符串strip()方法用于去除字符串前后的空格，也可以传入指定字符串去除对应内容。',
'strip,去空格,字符串处理'
),

(
'字符串count方法',
'String Count',
'数据容器',
'字符串count()方法用于统计指定字符或字符串出现的次数。',
'count,string count,统计'
),

(
'字符串遍历',
'String Traversal',
'数据容器',
'字符串可以通过for循环遍历其中的每一个字符。',
'字符串遍历,for循环,string traversal'
),

(
'序列',
'Sequence',
'数据容器',
'列表、元组、字符串都属于序列类型。序列中的元素都有顺序，可以通过下标访问。',
'序列,sequence,list,tuple,string'
),

(
'序列切片',
'Slicing',
'数据容器',
'序列切片可以通过序列[起始下标:结束下标:步长]获取指定范围的数据。结束下标不包含本身。',
'切片,slice,序列切片,下标'
),


(
'集合',
'Set',
'数据容器',
'集合是Python中的一种数据容器，使用{}定义。集合中的元素不能重复，并且集合是无序存储，因此没有下标索引。',
'集合,set,无序,不可重复'
),

(
'集合定义',
'Set Definition',
'数据容器',
'集合可以通过{元素1,元素2,...}定义。空集合不能使用{}定义，因为{}表示空字典，需要使用set()创建空集合。',
'集合定义,set(),空集合,{}'
),

(
'集合特点',
'Set Features',
'数据容器',
'集合具有三个主要特点：元素不可重复、元素无序、没有下标索引，因此不能通过索引访问集合中的元素。',
'集合特点,重复元素,无序,无索引'
),

(
'集合添加元素',
'Set Add',
'数据容器',
'集合可以使用add()方法向集合中添加元素。如果添加已经存在的元素，集合不会产生重复数据。',
'add,集合添加,元素'
),

(
'集合删除元素',
'Set Remove',
'数据容器',
'集合可以使用remove()方法删除指定元素。如果元素不存在，会产生异常。',
'remove,集合删除'
),

(
'集合随机取出元素',
'Set Pop',
'数据容器',
'集合可以使用pop()方法随机取出一个元素，并将该元素从集合中删除。',
'pop,集合取出元素'
),

(
'集合清空',
'Set Clear',
'数据容器',
'集合可以使用clear()方法删除集合中的所有元素。',
'clear,集合清空'
),

(
'集合差集',
'Set Difference',
'数据容器',
'集合difference()方法用于取出两个集合中第一个集合有，而第二个集合没有的元素。',
'difference,集合差集,集合运算'
),

(
'集合差集更新',
'Set Difference Update',
'数据容器',
'difference_update()方法用于消除两个集合的差集，会直接修改原集合，删除原集合中与另一个集合相同的元素。',
'difference_update,集合修改,差集'
),

(
'集合合并',
'Union',
'数据容器',
'集合union()方法可以将两个集合合并，返回一个新的集合，重复元素只保留一个。',
'union,集合合并'
),

(
'集合遍历',
'Set Traversal',
'数据容器',
'由于集合没有下标索引，因此不能使用while循环遍历，只能使用for循环遍历集合中的元素。',
'集合遍历,for循环,无索引'
),

(
'字典',
'Dictionary',
'数据容器',
'字典是Python中一种以键值对(key-value)形式存储数据的数据容器。字典中的每个元素由一个key和对应的value组成。',
'字典,dict,key,value,键值对'
),

(
'字典定义',
'Dictionary Definition',
'数据容器',
'字典使用{}定义，格式为{key:value,key:value}。空字典可以使用{}或者dict()创建。',
'字典定义,dict(),键值对'
),

(
'字典特点',
'Dictionary Features',
'数据容器',
'字典中的key不能重复，通过key可以快速找到对应的value。字典中的key和value可以是多种数据类型，但key不能是字典类型。',
'dict特点,key,value,key唯一'
),

(
'字典访问元素',
'Dictionary Access',
'数据容器',
'字典可以通过字典名[key]的方式获取对应value。如果key不存在，会产生异常。',
'字典访问,key,value'
),

(
'字典嵌套',
'Nested Dictionary',
'数据容器',
'字典中的key和value可以存储其他数据类型，也可以进行嵌套，例如字典中存储列表、字典等结构。',
'字典嵌套,nested dictionary'
),

(
'字典新增元素',
'Dictionary Add',
'数据容器',
'通过字典[key]=value可以新增键值对。当key不存在时，会向字典中添加新的元素。',
'字典新增,dict add,key value'
),

(
'字典修改元素',
'Dictionary Update',
'数据容器',
'通过字典[key]=value可以修改已有key对应的value。当key已经存在时，会覆盖原来的value。',
'字典修改,dict update'
),

(
'字典删除元素',
'Dictionary Pop',
'数据容器',
'字典可以使用pop(key)删除指定键值对，并返回被删除key对应的value。',
'字典删除,pop,key'
),

(
'字典清空',
'Dictionary Clear',
'数据容器',
'字典可以使用clear()方法删除所有键值对，使字典变为空字典。',
'dict clear,字典清空'
),

(
'字典获取全部key',
'Dictionary Keys',
'数据容器',
'字典keys()方法可以获取字典中所有的key。',
'keys,key列表,字典遍历'
),

(
'字典长度',
'Dictionary Length',
'数据容器',
'len()函数可以统计字典中键值对的数量。',
'len,字典长度'
),

(
'字典遍历',
'Dictionary Traversal',
'数据容器',
'字典可以使用for循环遍历。直接遍历字典时获取的是key，也可以通过keys()获取所有key后进行遍历。',
'字典遍历,for,key'
),

(
'数据容器通用统计',
'Container Statistics',
'数据容器',
'Python提供len()、max()、min()等函数，可以对多个数据容器进行统计操作。',
'len,max,min,数据容器操作'
),

(
'数据容器类型转换',
'Container Conversion',
'数据容器',
'Python可以使用list()、tuple()、str()、set()进行数据容器之间的转换。将字典转换为其他容器时，默认只保留字典中的key。',
'类型转换,list,tuple,set,dict'
),

(
'数据容器排序',
'Sorted',
'数据容器',
'sorted()函数可以对数据容器中的元素进行排序，并返回一个新的列表。默认按照从小到大排序，添加reverse=True可以进行降序排序。',
'sorted,排序,reverse'
),


(
'文件编码',
'File Encoding',
'文件',
'计算机只能识别二进制数据，因此文本内容需要通过编码转换成计算机能够识别的数据形式。Python中常用编码格式是UTF-8。',
'编码,UTF-8,二进制'
),

(
'文件打开',
'Open File',
'文件',
'Python使用open()函数打开文件，返回一个文件对象。基本格式为open(name,mode,encoding)，其中name表示文件名，mode表示打开模式，encoding表示编码格式。',
'open,文件打开,file对象'
),

(
'文件打开模式',
'File Mode',
'文件',
'文件打开模式常见有r（只读）、w（写入）、a（追加）。不同模式决定文件的读写方式。',
'r,w,a,文件模式'
),

(
'文件读取read',
'File Read',
'文件',
'文件对象的read()方法可以读取文件内容。传入num参数可以指定读取的数据长度，不传参数时读取全部内容。',
'read,读取文件,num'
),

(
'文件指针',
'File Pointer',
'文件',
'文件读取操作具有指针机制。连续调用read()等读取方法时，会从上一次读取结束的位置继续读取，而不是重新从文件开头开始。',
'文件指针,读取位置'
),

(
'文件读取全部行',
'Read Lines',
'文件',
'readlines()方法可以读取文件所有行，并将每一行作为一个元素存储到列表中返回。',
'readlines,列表,文件读取'
),

(
'文件读取单行',
'Read Line',
'文件',
'readline()方法每次读取文件中的一行内容。',
'readline,读取一行'
),

(
'for循环读取文件',
'Read File By For',
'文件',
'文件对象可以直接使用for循环遍历，每次循环获取文件中的一行内容。',
'for循环,文件遍历'
),

(
'文件关闭',
'Close File',
'文件',
'文件使用完成后应该调用close()方法关闭文件，释放文件资源。',
'close,关闭文件'
),

(
'with open文件操作',
'With Open',
'文件',
'with open() as f语法可以自动管理文件资源，当代码执行结束后会自动关闭文件，不需要手动调用close()。',
'with open,自动关闭文件'
),

(
'文件写入',
'Write File',
'文件',
'文件对象write()方法可以向文件中写入指定内容。使用w模式打开文件时，如果文件不存在会创建文件，如果文件存在会清空原内容。',
'write,文件写入,w模式'
),

(
'文件刷新',
'Flush File',
'文件',
'flush()方法用于将缓存在内存中的文件内容真正写入磁盘。close()方法内部也包含flush操作。',
'flush,文件保存'
),

(
'文件追加',
'Append File',
'文件',
'a模式用于文件追加写入，会在原有文件内容后继续添加新的内容，而不会清空原内容。',
'a模式,追加写入'
),

(
'异常',
'Exception',
'异常模块包',
'异常是程序运行过程中出现的错误。如果不进行处理，程序会直接停止运行。',
'异常,error,程序错误'
),

(
'异常捕获',
'Exception Handling',
'异常模块包',
'异常捕获是提前对可能发生的错误进行处理，使程序不会因为异常直接结束。',
'异常捕获,try except'
),

(
'try except语句',
'Try Except',
'异常模块包',
'try except结构用于捕获异常。try中编写可能产生错误的代码，except中编写出现异常后的处理代码。',
'try,except,异常处理'
),

(
'捕获指定异常',
'Specific Exception',
'异常模块包',
'except后可以指定具体异常类型，例如NameError，只处理指定类型的错误。',
'NameError,指定异常'
),

(
'异常对象as e',
'Exception Object',
'异常模块包',
'捕获异常时可以使用as e保存异常对象，通过e可以获取异常相关信息。',
'as e,异常对象'
),

(
'捕获多个异常',
'Multiple Exception',
'异常模块包',
'捕获多个异常时，可以使用元组形式将多个异常类型写在except后面。',
'多个异常,元组'
),

(
'Exception捕获所有异常',
'Exception Class',
'异常模块包',
'Exception是所有普通异常的父类，可以通过except Exception as e捕获程序中的大部分异常。',
'Exception,所有异常'
),

(
'异常else',
'Exception Else',
'异常模块包',
'try except结构中的else会在没有发生异常时执行。',
'else,异常处理'
),

(
'异常finally',
'Exception Finally',
'异常模块包',
'finally中的代码无论是否发生异常都会执行，常用于释放资源，例如关闭文件。',
'finally,资源释放'
),

(
'异常传递',
'Exception Propagation',
'异常模块包',
'当函数内部出现异常且没有处理时，异常会向调用该函数的位置继续传递，直到被捕获或者程序结束。',
'异常传递,函数调用'
),

(
'模块',
'Module',
'异常模块包',
'模块本质上是一个Python文件，以.py作为扩展名。模块可以封装变量、函数和类，方便代码复用。',
'模块,py文件,代码复用'
),

(
'import导入模块',
'Import Module',
'异常模块包',
'import 模块名可以导入整个模块，之后通过模块名.功能名的方式调用模块中的内容。',
'import,module'
),

(
'from import导入',
'From Import',
'异常模块包',
'from 模块名 import 功能名可以直接导入模块中的指定功能，调用时不需要添加模块名。',
'from import,函数导入'
),

(
'import别名',
'Import Alias',
'异常模块包',
'使用as关键字可以为导入的模块或者功能设置别名，方便后续调用。',
'as,模块别名'
),

(
'自定义模块',
'Custom Module',
'异常模块包',
'创建一个新的Python文件即可创建自定义模块，但文件名需要符合标识符命名规则。',
'自定义模块,python文件'
),

(
'模块测试入口',
'Main Function',
'异常模块包',
'在模块中使用if __name__ == "__main__":可以判断当前文件是否直接运行，避免被其他模块导入时自动执行测试代码。',
'__name__,main入口'
),

(
'__all__变量',
'All Variable',
'异常模块包',
'模块中的__all__变量可以控制使用from 模块 import *时允许导入的内容。',
'__all__,模块导入'
),

(
'包',
'Package',
'异常模块包',
'Python中的包本质是一个文件夹，里面包含多个模块以及一个__init__.py文件，用于组织多个模块。',
'package,__init__.py'
),

(
'导入包',
'Import Package',
'异常模块包',
'导入包可以通过import 包名.模块名、from 包名 import 模块名等方式完成。',
'包导入,module package'
),

(
'第三方包安装',
'Install Package',
'异常模块包',
'Python可以通过pip工具安装第三方包，例如requests等，使程序拥有更多功能。',
'pip,第三方库,安装'
),


(
'类',
'Class',
'面向对象',
'类是对现实事物进行抽象后的代码表示。类中包含属性（数据）和方法（行为）。',
'class,属性,方法,对象'
),

(
'对象',
'Object',
'面向对象',
'对象是类创建出来的具体实例。通过对象可以访问类中的属性和方法。',
'对象,实例,类对象'
),

(
'创建对象',
'Create Object',
'面向对象',
'通过类名()可以创建对象。例如：student = Student()。',
'类名(),创建对象'
),

(
'成员变量',
'Member Variable',
'面向对象',
'定义在类中的变量称为成员变量，用于描述对象的数据特征。',
'成员变量,属性'
),

(
'成员方法',
'Member Method',
'面向对象',
'定义在类中的函数称为成员方法，用于描述对象能够执行的行为。',
'成员方法,类方法'
),

(
'self参数',
'Self Parameter',
'面向对象',
'成员方法必须定义self参数，表示当前对象本身。在方法内部通过self访问对象的成员变量和成员方法。',
'self,当前对象'
),

(
'self访问成员变量',
'Access Member Variable',
'面向对象',
'在类的方法中访问成员变量需要使用self.成员变量的形式。',
'self.,成员变量'
),

(
'self访问成员方法',
'Access Member Method',
'面向对象',
'在类的方法中调用其他成员方法需要使用self.方法名()。',
'self,调用方法'
),

(
'构造方法',
'Constructor',
'面向对象',
'Python中的构造方法是__init__()，创建对象时会自动执行，用于完成对象初始化。',
'__init__,构造方法'
),

(
'构造方法传参',
'Constructor Parameter',
'面向对象',
'创建对象时传入的参数会自动传递给__init__方法，用于初始化对象属性。',
'初始化,参数传递'
),

(
'魔术方法',
'Magic Method',
'面向对象',
'Python中以双下划线开头和结尾的方法称为魔术方法，例如__init__、__str__。',
'魔术方法,双下划线'
),

(
'__str__方法',
'Str Method',
'面向对象',
'__str__方法用于控制对象转换为字符串时显示的内容，例如print对象时输出自定义信息。',
'__str__,字符串转换'
),

(
'__lt__方法',
'Less Than Method',
'面向对象',
'__lt__方法用于重载小于符号<，可以自定义对象之间的小于比较规则。',
'__lt__,比较运算'
),

(
'__le__方法',
'Less Equal Method',
'面向对象',
'__le__方法用于重载小于等于符号<=，定义对象比较规则。',
'__le__,比较'
),

(
'__eq__方法',
'Equal Method',
'面向对象',
'__eq__方法用于重载等于符号==，定义两个对象是否相等。',
'__eq__,对象比较'
),

(
'封装',
'Encapsulation',
'面向对象',
'封装是将数据和操作数据的方法组合到一起，同时隐藏对象内部实现细节。',
'封装,隐藏数据'
),

(
'私有成员',
'Private Member',
'面向对象',
'在变量名或方法名前添加两个下划线__可以定义私有成员，限制外部直接访问。',
'私有变量,__'
),

(
'继承',
'Inheritance',
'面向对象',
'继承允许子类拥有父类已有的属性和方法，提高代码复用性。',
'继承,父类,子类'
),

(
'单继承',
'Single Inheritance',
'面向对象',
'一个子类继承一个父类的形式称为单继承。',
'单继承'
),

(
'多继承',
'Multiple Inheritance',
'面向对象',
'一个子类同时继承多个父类的形式称为多继承。',
'多继承'
),

(
'继承顺序',
'Inheritance Order',
'面向对象',
'多继承中如果多个父类存在同名成员，Python按照继承顺序查找并调用对应成员。',
'继承顺序,查找'
),

(
'方法复写',
'Override',
'面向对象',
'子类可以重新定义父类中的方法，使子类拥有不同的实现方式，这称为方法复写。',
'复写,override'
),

(
'调用父类成员',
'Call Parent Member',
'面向对象',
'子类复写父类方法后，可以通过父类名.方法()或者super().方法()调用父类成员。',
'super(),父类调用'
),

(
'多态',
'Polymorphism',
'面向对象',
'多态指同一个方法作用于不同对象时，可以产生不同的执行结果。',
'多态,不同对象'
),

(
'抽象类',
'Abstract Class',
'面向对象',
'抽象类用于定义统一规范，父类中的方法可以只定义形式，不提供具体实现。',
'抽象类,接口'
),

(
'类型注解',
'Type Annotation',
'面向对象',
'类型注解用于标明变量、参数和返回值的数据类型，提高代码可读性。',
'类型注解,type hint'
),

(
'变量类型注解',
'Variable Annotation',
'面向对象',
'变量可以通过变量名:类型的形式添加类型说明。',
'变量注解'
),

(
'函数参数类型注解',
'Parameter Annotation',
'面向对象',
'函数参数可以在参数后添加类型说明，例如def func(name:str)。',
'参数注解'
),

(
'函数返回值注解',
'Return Annotation',
'面向对象',
'函数可以使用->类型标明返回值类型。',
'返回值注解'
),

(
'Union类型注解',
'Union Annotation',
'面向对象',
'Union可以表示一个变量可能属于多个类型，需要从typing模块导入Union。',
'Union,typing'
)
""")