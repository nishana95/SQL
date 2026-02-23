import os

host = "localhost"
user = "root"
password = "sql_1224#"  
database = "mydatarestore"
backup_file = "backup_20260223173559.sql"

os.system(f"mysql -u {user} -p {database} < {backup_file}") 
print(f"Database restored successfully from file: {backup_file}")
