import sqlite3
from datetime import datetime
import hashlib

class Database:
    def __init__(self, db_name='powertrack.db'):
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        """Get a database connection"""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """Initialize database with users table"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Drop workout_logs table if it exists (cleanup)
        cursor.execute("DROP TABLE IF EXISTS workout_logs")
        
        # Create users table
        cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL,
            age INTEGER,
            weight REAL,
            height REAL,
            experience TEXT,
            created_date TEXT,
            last_login TEXT
        )''')
        
        conn.commit()
        conn.close()
        print("✅ Database initialized successfully")
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, full_name, username, email, password, age=None, weight=None, height=None, experience='Beginner'):
        """Register a new user in the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Hash the password
            hashed_password = self.hash_password(password)
            
            # Insert user into database
            cursor.execute('''INSERT INTO users 
                (username, email, password, full_name, age, weight, height, experience, created_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (username, email, hashed_password, full_name,
                 age, weight, height, experience,
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            
            conn.commit()
            user_id = cursor.lastrowid
            print(f"✅ User registered successfully: {username} (ID: {user_id})")
            return {'success': True, 'user_id': user_id, 'message': 'Registration successful'}
            
        except sqlite3.IntegrityError as e:
            error_msg = str(e).lower()
            if "username" in error_msg:
                return {'success': False, 'message': 'Username already exists'}
            elif "email" in error_msg:
                return {'success': False, 'message': 'Email already registered'}
            else:
                return {'success': False, 'message': f'Registration failed: {str(e)}'}
        finally:
            conn.close()
    
    def login_user(self, username, password):
        """Authenticate a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Hash the provided password
            hashed_password = self.hash_password(password)
            
            # Find user with matching username and password
            cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?',
                          (username, hashed_password))
            user = cursor.fetchone()
            
            if user:
                # Update last login
                cursor.execute('UPDATE users SET last_login = ? WHERE id = ?',
                              (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user[0]))
                conn.commit()
                
                # Get column names
                columns = [description[0] for description in cursor.description]
                user_dict = dict(zip(columns, user))
                
                print(f"✅ User logged in successfully: {username}")
                return {'success': True, 'user': user_dict, 'message': 'Login successful'}
            else:
                return {'success': False, 'message': 'Invalid username or password'}
                
        finally:
            conn.close()
    
    def get_user_by_id(self, user_id):
        """Get user details by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        
        conn.close()
        
        if user:
            # Get column names
            columns = [description[0] for description in cursor.description]
            user_dict = dict(zip(columns, user))
            return user_dict
        return None
    
    def get_user_by_username(self, username):
        """Get user details by username"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        
        conn.close()
        
        if user:
            # Get column names
            columns = [description[0] for description in cursor.description]
            user_dict = dict(zip(columns, user))
            return user_dict
        return None
    
    def update_user_profile(self, user_id, full_name=None, age=None, weight=None, height=None, experience=None):
        """Update user profile information"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Build dynamic update query
            updates = []
            values = []
            
            if full_name is not None:
                updates.append("full_name = ?")
                values.append(full_name)
            if age is not None:
                updates.append("age = ?")
                values.append(age)
            if weight is not None:
                updates.append("weight = ?")
                values.append(weight)
            if height is not None:
                updates.append("height = ?")
                values.append(height)
            if experience is not None:
                updates.append("experience = ?")
                values.append(experience)
            
            if not updates:
                return {'success': False, 'message': 'No fields to update'}
            
            # Add user_id to values
            values.append(user_id)
            
            # Execute update
            query = f"UPDATE users SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, values)
            conn.commit()
            
            print(f"✅ User profile updated for ID: {user_id}")
            return {'success': True, 'message': 'Profile updated successfully'}
            
        except Exception as e:
            return {'success': False, 'message': f'Update failed: {str(e)}'}
        finally:
            conn.close()
    
    def change_password(self, user_id, old_password, new_password):
        """Change user password"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Verify old password
            cursor.execute('SELECT password FROM users WHERE id = ?', (user_id,))
            result = cursor.fetchone()
            
            if not result:
                return {'success': False, 'message': 'User not found'}
            
            stored_password = result[0]
            
            # Check if old password matches
            if stored_password != self.hash_password(old_password):
                return {'success': False, 'message': 'Current password is incorrect'}
            
            # Update to new password
            new_hashed = self.hash_password(new_password)
            cursor.execute('UPDATE users SET password = ? WHERE id = ?', (new_hashed, user_id))
            conn.commit()
            
            print(f"✅ Password changed for user ID: {user_id}")
            return {'success': True, 'message': 'Password changed successfully'}
            
        except Exception as e:
            return {'success': False, 'message': f'Password change failed: {str(e)}'}
        finally:
            conn.close()
    
    def delete_user(self, user_id):
        """Delete a user from the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            conn.commit()
            
            if cursor.rowcount > 0:
                print(f"✅ User deleted: ID {user_id}")
                return {'success': True, 'message': 'User deleted successfully'}
            else:
                return {'success': False, 'message': 'User not found'}
                
        except Exception as e:
            return {'success': False, 'message': f'Delete failed: {str(e)}'}
        finally:
            conn.close()
    
    def get_all_users(self):
        """Get all users (for admin purposes)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, username, email, full_name, age, weight, height, experience, created_date, last_login FROM users')
        users = cursor.fetchall()
        
        conn.close()
        
        # Get column names
        columns = ['id', 'username', 'email', 'full_name', 'age', 'weight', 'height', 'experience', 'created_date', 'last_login']
        users_list = [dict(zip(columns, user)) for user in users]
        
        return users_list
    
    def get_user_count(self):
        """Get total number of registered users"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM users')
        count = cursor.fetchone()[0]
        
        conn.close()
        return count
    
    def print_database_stats(self):
        """Print database statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get user count
        cursor.execute('SELECT COUNT(*) FROM users')
        user_count = cursor.fetchone()[0]
        
        # Get table info
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='users'")
        table_schema = cursor.fetchone()[0]
        
        conn.close()
        
        print("\n" + "="*50)
        print("📊 DATABASE STATISTICS")
        print("="*50)
        print(f"Database file: {self.db_name}")
        print(f"Total users: {user_count}")
        print("\nTable schema:")
        print(table_schema)
        print("="*50)

# Example usage
if __name__ == "__main__":
    # Initialize database
    db = Database()
    
    # Print stats
    db.print_database_stats()
    
    # Example: Register a new user
    result = db.register_user(
        full_name="John Doe",
        username="johndoe123",
        email="john@example.com",
        password="securepass123",
        age=25,
        weight=70.5,
        height=175.0,
        experience="Intermediate"
    )
    print(result)
    
    # Example: Login
    login_result = db.login_user("johndoe123", "securepass123")
    if login_result['success']:
        user = login_result['user']
        print(f"\n✅ Logged in as: {user['full_name']}")
    
    # Print final stats
    db.print_database_stats()