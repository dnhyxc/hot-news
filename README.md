## 数据库类型说明

简要说明：

- DateTime：用于定义日期时间类型的列，对应Python的datetime对象。

- Index：用于创建数据库索引，可以加快查询速度。

- Text：用于定义文本类型的列，适用于长文本。

- ForeignKey：用于定义外键约束，建立表之间的关系。

- Integer：用于定义整数类型的列。

- String：用于定义字符串类型的列，可指定长度。

详细说明：

- DateTime：列类型，对应数据库中的日期时间类型（如 DATETIME、TIMESTAMP）。在 Python 中映射为 datetime.datetime 对象，用于存储日期和时间。

- Index：用于创建数据库索引的类。可以定义单列或多列索引，以加速查询。在 ORM 中通常通过 __table_args__ 或在 Column 中设置 index=True 来间接使用。

- Text：列类型，对应数据库中的长文本类型（如 TEXT、CLOB）。适用于存储长度不确定的大段文本，不同于有限长度的字符串。

- ForeignKey：用于定义外键约束的类。通常作为 Column 的一个参数，指定该列引用另一张表的某列，建立表之间的关联关系。

- Integer：列类型，对应数据库中的整数类型（如 INTEGER）。在 Python 中映射为 int，用于存储整数值。

- String：列类型，对应数据库中的可变长度字符串类型（如 VARCHAR）。需要指定长度（如 String(50)），适用于存储较短的文本。
