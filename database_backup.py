import os

host = "localhost"
user = "root"
password = "sql_1224#"  
database = "database1"
backup_file = "backup.sql"

from datetime import datetime 

backup_file = f"backup_{datetime.now().strftime('%Y%m%d%H%M%S')}.sql"

os.system(f"mysqldump -u {user} -p {database} > {backup_file}")
print(f"Backup created successfully: {backup_file}")
