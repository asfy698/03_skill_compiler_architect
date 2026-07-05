import os
import sys
import unittest
import sqlite3
import shutil

# Ensure we can import from server
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Import the original test suite
from tests.test_suite import TestPipelineSystem

# Keep track of database states
db_backups = {}

# Custom tearDown implementation
def custom_tear_down(self):
    # Close logger connection
    try:
        self.logger.close()
    except Exception as e:
        print(f"Error closing logger in custom tearDown: {e}")
        
    # Copy/backup database before it's deleted (or if we choose not to delete it)
    if os.path.exists(self.db_path):
        backup_name = f"{self._testMethodName}_metrics.db"
        # Copy to working directory or tests directory
        backup_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", backup_name))
        shutil.copy(self.db_path, backup_path)
        db_backups[self._testMethodName] = backup_path
        print(f"[VERIFICATION] Backed up database for {self._testMethodName} to {backup_name}")

    # Now perform the original clean up of database
    if os.path.exists(self.db_path):
        try:
            os.remove(self.db_path)
        except Exception as e:
            print(f"Error removing {self.db_path}: {e}")

# Monkeypatch the tearDown method of the test case class
TestPipelineSystem.tearDown = custom_tear_down

def run_tests_and_extract():
    print("Starting Test Suite with Database Interception...")
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPipelineSystem)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "="*50)
    print("Database Extraction Results:")
    print("="*50)
    
    for test_name, db_file in db_backups.items():
        print(f"\nTest: {test_name}")
        print(f"DB Path: {db_file}")
        if not os.path.exists(db_file):
            print("  DB file not found!")
            continue
            
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        
        # Query tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [t[0] for t in cursor.fetchall()]
        print(f"  Available Tables: {tables}")
        
        for table in ["fer_logs", "kpi_benchmarks"]:
            if table in tables:
                print(f"  Table: {table}")
                cursor.execute(f"PRAGMA table_info({table})")
                columns = [c[1] for c in cursor.fetchall()]
                print(f"    Columns: {columns}")
                
                cursor.execute(f"SELECT * FROM {table}")
                rows = cursor.fetchall()
                print(f"    Rows count: {len(rows)}")
                for row in rows:
                    print(f"    Row: {row}")
            else:
                print(f"  Table: {table} (NOT FOUND)")
                
        conn.close()
        # Clean up the backup file to keep the workspace clean
        try:
            os.remove(db_file)
            print(f"  Cleaned up backup: {db_file}")
        except Exception as e:
            print(f"  Error cleaning up backup {db_file}: {e}")

if __name__ == "__main__":
    run_tests_and_extract()
