import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import hashlib

class PowerTrackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PowerTrack - Home Workout App")
        self.root.geometry("1400x850")
        self.root.configure(bg='#f5f5f5')
        
        # Initialize database with only users table
        self.init_database()
        self.current_user = None
        
        # Load exercise data
        self.load_exercise_data()
        
        # For demo purposes, create a demo user
        self.create_demo_user()
        
        # Auto-login with demo user
        self.auto_login_demo()
    
    def init_database(self):
        """Initialize database with only users table"""
        conn = sqlite3.connect('powertrack.db')
        cursor = conn.cursor()
        
        # Drop workout_logs table if it exists (cleanup)
        cursor.execute("DROP TABLE IF EXISTS workout_logs")
        
        # Create only users table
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
    
    def create_demo_user(self):
        """Create a demo user for testing"""
        conn = sqlite3.connect('powertrack.db')
        cursor = conn.cursor()
        
        # Check if demo user exists
        cursor.execute("SELECT * FROM users WHERE username = 'demo'")
        user = cursor.fetchone()
        
        if not user:
            # Create demo user
            hashed_password = self.hash_password('demo123')
            cursor.execute('''INSERT INTO users 
                (username, email, password, full_name, age, weight, height, experience, created_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                ('demo', 'demo@example.com', hashed_password, 'Demo User',
                 25, 70, 175, 'Intermediate',
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
        
        conn.close()
    
    def auto_login_demo(self):
        """Automatically login with demo user"""
        conn = sqlite3.connect('powertrack.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = 'demo'")
        user = cursor.fetchone()
        conn.close()
        
        if user:
            self.current_user = user
    
    def load_exercise_data(self):
        """Load comprehensive exercise data with difficulty levels"""
        self.exercises = {
            'Chest': {
                'icon': '🏋️',
                'color': '#FF6B6B',
                'exercises': {
                    'Beginner': [
                        {'name': 'Push-ups', 'sets': '3', 'reps': '10-15', 'equipment': 'Body weight', 
                         'description': 'Classic push-up targeting chest and triceps',
                         'instructions': [
                             '1. Start in plank position with hands shoulder-width apart',
                             '2. Lower your body until chest nearly touches the ground',
                             '3. Keep your back straight and core engaged',
                             '4. Push back up to starting position',
                             '5. Breathe in on the way down, out on the way up'
                         ]},
                        {'name': 'Incline Push-ups', 'sets': '3', 'reps': '12-15', 'equipment': 'Bench/Chair', 
                         'description': 'Easier variation with hands elevated',
                         'instructions': [
                             '1. Place hands on an elevated surface (bench/chair)',
                             '2. Walk feet back until body is at an angle',
                             '3. Lower chest toward the surface',
                             '4. Push back up to starting position',
                             '5. Keep body straight throughout'
                         ]},
                        {'name': 'Knee Push-ups', 'sets': '3', 'reps': '12-15', 'equipment': 'Mat', 
                         'description': 'Modified push-up on knees',
                         'instructions': [
                             '1. Start on hands and knees on the mat',
                             '2. Keep your back straight and core tight',
                             '3. Lower your upper body toward the ground',
                             '4. Push back up to starting position',
                             '5. Great for building strength'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Decline Push-ups', 'sets': '3', 'reps': '10-12', 'equipment': 'Bench', 
                         'description': 'Feet elevated for more difficulty',
                         'instructions': [
                             '1. Place feet on bench, hands on ground',
                             '2. Body should form a straight line',
                             '3. Lower chest toward the ground',
                             '4. Push up explosively',
                             '5. Targets upper chest more'
                         ]},
                        {'name': 'Diamond Push-ups', 'sets': '3', 'reps': '8-12', 'equipment': 'Mat', 
                         'description': 'Close grip for triceps focus',
                         'instructions': [
                             '1. Form a diamond shape with thumbs and index fingers',
                             '2. Place hands under chest',
                             '3. Lower yourself keeping elbows close',
                             '4. Push back up focusing on triceps',
                             '5. Excellent for arm development'
                         ]},
                        {'name': 'Wide Push-ups', 'sets': '3', 'reps': '10-12', 'equipment': 'Mat', 
                         'description': 'Wider grip for outer chest',
                         'instructions': [
                             '1. Place hands wider than shoulder width',
                             '2. Point fingers slightly outward',
                             '3. Lower chest toward ground',
                             '4. Push back up focusing on chest',
                             '5. Targets outer chest muscles'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'One-arm Push-ups', 'sets': '3', 'reps': '5-8', 'equipment': 'Mat', 
                         'description': 'Single arm push-up',
                         'instructions': [
                             '1. Spread feet wider for balance',
                             '2. Place one hand behind back',
                             '3. Lower chest with control',
                             '4. Push up using single arm',
                             '5. Keep body straight throughout'
                         ]},
                        {'name': 'Clap Push-ups', 'sets': '3', 'reps': '6-10', 'equipment': 'Mat', 
                         'description': 'Explosive push-up with clap',
                         'instructions': [
                             '1. Explode up from bottom position',
                             '2. Clap hands quickly at the top',
                             '3. Land with bent elbows to absorb impact',
                             '4. Immediately go into next rep',
                             '5. Requires good explosive strength'
                         ]},
                        {'name': 'Archer Push-ups', 'sets': '3', 'reps': '6-8', 'equipment': 'Mat', 
                         'description': 'Side to side push-up variation',
                         'instructions': [
                             '1. Start with wide hand position',
                             '2. Shift weight to one side',
                             '3. Bend one arm, keep other straight',
                             '4. Push back to center',
                             '5. Alternate sides each rep'
                         ]},
                    ]
                }
            },
            'Back': {
                'icon': '🔙',
                'color': '#4ECDC4',
                'exercises': {
                    'Beginner': [
                        {'name': 'Superman Hold', 'sets': '3', 'reps': '30 sec', 'equipment': 'Mat', 
                         'description': 'Lie face down, lift arms and legs',
                         'instructions': [
                             '1. Lie face down on mat',
                             '2. Extend arms forward and legs back',
                             '3. Lift arms, chest, and legs simultaneously',
                             '4. Hold position, squeezing lower back',
                             '5. Slowly lower back down'
                         ]},
                        {'name': 'Cat-Cow Stretch', 'sets': '3', 'reps': '10', 'equipment': 'Mat', 
                         'description': 'Spine mobility exercise',
                         'instructions': [
                             '1. Start on hands and knees',
                             '2. Arch back up like a cat (exhale)',
                             '3. Drop belly down, lift head (inhale)',
                             '4. Move slowly with breath',
                             '5. Great for spine mobility'
                         ]},
                        {'name': 'Table Top Rows', 'sets': '3', 'reps': '12', 'equipment': 'Mat', 
                         'description': 'On hands and knees, pull elbow up',
                         'instructions': [
                             '1. Start on hands and knees',
                             '2. Place one hand on a small weight',
                             '3. Pull elbow up, squeezing back',
                             '4. Lower with control',
                             '5. Alternate sides'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Reverse Snow Angels', 'sets': '3', 'reps': '12', 'equipment': 'Mat', 
                         'description': 'Lie face down, move arms like snow angels',
                         'instructions': [
                             '1. Lie face down, arms at sides',
                             '2. Lift arms and chest slightly',
                             '3. Move arms in arc like snow angels',
                             '4. Squeeze shoulder blades',
                             '5. Control the movement'
                         ]},
                        {'name': 'Bird Dog', 'sets': '3', 'reps': '10 each', 'equipment': 'Mat', 
                         'description': 'Balance on hands and knees',
                         'instructions': [
                             '1. Start on hands and knees',
                             '2. Extend right arm forward',
                             '3. Extend left leg back',
                             '4. Hold for balance',
                             '5. Alternate sides'
                         ]},
                        {'name': 'Glute Bridge', 'sets': '3', 'reps': '15', 'equipment': 'Mat', 
                         'description': 'Hips up for lower back',
                         'instructions': [
                             '1. Lie on back, knees bent',
                             '2. Feet flat on floor',
                             '3. Lift hips toward ceiling',
                             '4. Squeeze glutes at top',
                             '5. Lower with control'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Pull-ups', 'sets': '3', 'reps': '8-12', 'equipment': 'Bar', 
                         'description': 'Classic back builder',
                         'instructions': [
                             '1. Grip bar with hands shoulder-width',
                             '2. Hang with arms fully extended',
                             '3. Pull up until chin clears bar',
                             '4. Lower with control',
                             '5. Keep core tight'
                         ]},
                        {'name': 'Inverted Rows', 'sets': '3', 'reps': '10-12', 'equipment': 'Table/Bar', 
                         'description': 'Bodyweight rows under table',
                         'instructions': [
                             '1. Lie under sturdy table/bar',
                             '2. Grip edge, body straight',
                             '3. Pull chest toward edge',
                             '4. Squeeze back at top',
                             '5. Lower with control'
                         ]},
                        {'name': 'Back Extension', 'sets': '3', 'reps': '15', 'equipment': 'Mat', 
                         'description': 'Lift chest off ground',
                         'instructions': [
                             '1. Lie face down, hands behind head',
                             '2. Lift chest off ground',
                             '3. Squeeze lower back',
                             '4. Hold briefly at top',
                             '5. Lower with control'
                         ]},
                    ]
                }
            },
            'Legs': {
                'icon': '🦵',
                'color': '#FFE66D',
                'exercises': {
                    'Beginner': [
                        {'name': 'Bodyweight Squats', 'sets': '3', 'reps': '12-15', 'equipment': 'None', 
                         'description': 'Basic squat movement',
                         'instructions': [
                             '1. Stand with feet shoulder-width apart',
                             '2. Keep chest up, back straight',
                             '3. Sit back like sitting in a chair',
                             '4. Go down until thighs are parallel',
                             '5. Push through heels to stand'
                         ]},
                        {'name': 'Forward Lunges', 'sets': '3', 'reps': '10 each', 'equipment': 'None', 
                         'description': 'Step forward into lunge',
                         'instructions': [
                             '1. Step forward with right leg',
                             '2. Lower hips until both knees bent 90°',
                             '3. Keep front knee over ankle',
                             '4. Push off to return to start',
                             '5. Alternate legs'
                         ]},
                        {'name': 'Calf Raises', 'sets': '3', 'reps': '15-20', 'equipment': 'Wall', 
                         'description': 'Raise heels up and down',
                         'instructions': [
                             '1. Stand with feet hip-width apart',
                             '2. Hold wall for balance',
                             '3. Rise up onto toes as high as possible',
                             '4. Hold for a moment at the top',
                             '5. Lower back down slowly'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Jump Squats', 'sets': '3', 'reps': '10-12', 'equipment': 'None', 
                         'description': 'Explosive squat jumps',
                         'instructions': [
                             '1. Lower into a squat position',
                             '2. Explode up into a jump',
                             '3. Land softly with bent knees',
                             '4. Immediately go into next rep',
                             '5. Keep core engaged throughout'
                         ]},
                        {'name': 'Bulgarian Split Squats', 'sets': '3', 'reps': '8 each', 'equipment': 'Chair', 
                         'description': 'Rear foot elevated on chair',
                         'instructions': [
                             '1. Place one foot on chair behind you',
                             '2. Front foot forward, torso upright',
                             '3. Lower until front thigh is parallel',
                             '4. Push through front heel to rise',
                             '5. Keep knee tracking over toes'
                         ]},
                        {'name': 'Curtsy Lunges', 'sets': '3', 'reps': '10 each', 'equipment': 'None', 
                         'description': 'Lunge crossing behind',
                         'instructions': [
                             '1. Step right leg behind left',
                             '2. Bend both knees into lunge',
                             '3. Like a curtsy motion',
                             '4. Return to starting position',
                             '5. Alternate sides'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Pistol Squats', 'sets': '3', 'reps': '5-8 each', 'equipment': 'None', 
                         'description': 'Full single leg squat',
                         'instructions': [
                             '1. Extend one leg forward',
                             '2. Lower down on standing leg',
                             '3. Keep heel on the ground',
                             '4. Go as low as you can',
                             '5. Push back up to start'
                         ]},
                        {'name': 'Jump Lunges', 'sets': '3', 'reps': '12 each', 'equipment': 'None', 
                         'description': 'Explosive alternating lunges',
                         'instructions': [
                             '1. Start in lunge position',
                             '2. Explode up and switch legs in air',
                             '3. Land softly in lunge',
                             '4. Immediately go into next rep',
                             '5. Keep chest up throughout'
                         ]},
                        {'name': 'Box Jumps', 'sets': '3', 'reps': '8-10', 'equipment': 'Box/Chair', 
                         'description': 'Jump onto elevated surface',
                         'instructions': [
                             '1. Stand facing sturdy box',
                             '2. Dip down then explode up',
                             '3. Land softly on box',
                             '4. Step down carefully',
                             '5. Focus on soft landing'
                         ]},
                    ]
                }
            },
            'Shoulders': {
                'icon': '🏋️',
                'color': '#A37BFF',
                'exercises': {
                    'Beginner': [
                        {'name': 'Arm Circles', 'sets': '3', 'reps': '30 sec', 'equipment': 'None', 
                         'description': 'Small circular movements',
                         'instructions': [
                             '1. Stand with arms extended to sides',
                             '2. Make small circles forward',
                             '3. Gradually increase circle size',
                             '4. Reverse direction',
                             '5. Keep shoulders relaxed'
                         ]},
                        {'name': 'Shoulder Taps', 'sets': '3', 'reps': '20', 'equipment': 'Mat', 
                         'description': 'In plank, tap shoulders',
                         'instructions': [
                             '1. Start in plank position',
                             '2. Lift right hand to tap left shoulder',
                             '3. Return hand to ground',
                             '4. Alternate sides',
                             '5. Keep hips stable'
                         ]},
                        {'name': 'Wall Angels', 'sets': '3', 'reps': '10', 'equipment': 'Wall', 
                         'description': 'Slide arms against wall',
                         'instructions': [
                             '1. Stand with back against wall',
                             '2. Arms bent at 90°, against wall',
                             '3. Slide arms up slowly',
                             '4. Slide back down',
                             '5. Keep contact with wall'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Pike Push-ups', 'sets': '3', 'reps': '8-10', 'equipment': 'Mat', 
                         'description': 'Hips up, push-up position',
                         'instructions': [
                             '1. Start in downward dog position',
                             '2. Hips up, body forms inverted V',
                             '3. Lower head toward ground',
                             '4. Push back up',
                             '5. Great for shoulder strength'
                         ]},
                        {'name': 'Dolphin Push-ups', 'sets': '3', 'reps': '8-10', 'equipment': 'Mat', 
                         'description': 'From dolphin pose',
                         'instructions': [
                             '1. Start on forearms in dolphin pose',
                             '2. Shoulders over elbows',
                             '3. Lower head toward ground',
                             '4. Push back up',
                             '5. Engages shoulders and core'
                         ]},
                        {'name': 'Scapular Push-ups', 'sets': '3', 'reps': '12', 'equipment': 'Mat', 
                         'description': 'Shoulder blade movement',
                         'instructions': [
                             '1. Start in plank position',
                             '2. Keep arms straight',
                             '3. Squeeze shoulder blades together',
                             '4. Let chest drop slightly',
                             '5. Return to start'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Handstand Hold', 'sets': '3', 'reps': '30 sec', 'equipment': 'Wall', 
                         'description': 'Against wall for balance',
                         'instructions': [
                             '1. Kick up against wall',
                             '2. Hands shoulder-width apart',
                             '3. Engage core',
                             '4. Point toes',
                             '5. Hold position'
                         ]},
                        {'name': 'Handstand Push-ups', 'sets': '3', 'reps': '5-8', 'equipment': 'Wall', 
                         'description': 'Full handstand push-ups',
                         'instructions': [
                             '1. Get into handstand against wall',
                             '2. Lower head toward ground',
                             '3. Push back up',
                             '4. Keep tight form',
                             '5. Use wall for support'
                         ]},
                        {'name': 'Hindu Push-ups', 'sets': '3', 'reps': '8-10', 'equipment': 'Mat', 
                         'description': 'Arcing push-up movement',
                         'instructions': [
                             '1. Start in downward dog',
                             '2. Dive head down and forward',
                             '3. Arch back like cobra',
                             '4. Return to downward dog',
                             '5. Continuous fluid motion'
                         ]},
                    ]
                }
            }
        }
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_homepage(self):
        self.clear_window()
        
        # Main container
        main = tk.Frame(self.root, bg='#f5f5f5')
        main.pack(fill='both', expand=True)
        
        # Header
        header = tk.Frame(main, bg='#2c3e50', height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="💪 PowerTrack", font=('Arial', 24, 'bold'),
                bg='#2c3e50', fg='white').pack(side='left', padx=30, pady=20)
        
        tk.Label(header, text=f"Welcome, {self.current_user[4]}!", 
                font=('Arial', 14), bg='#2c3e50', fg='#ecf0f1'
                ).pack(side='right', padx=20, pady=25)
        
        # Content area
        content = tk.Frame(main, bg='#f5f5f5')
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(content, text="CHOOSE YOUR WORKOUT", font=('Arial', 24, 'bold'),
                bg='#f5f5f5', fg='#2c3e50').pack(pady=(0, 30))
        
        # Body parts grid (2 columns)
        grid_frame = tk.Frame(content, bg='#f5f5f5')
        grid_frame.pack(expand=True)
        
        # Configure grid columns
        for i in range(2):
            grid_frame.columnconfigure(i, weight=1, uniform='col')
            grid_frame.rowconfigure(i, weight=1, uniform='row')
        
        # Create large body part buttons
        body_parts = list(self.exercises.keys())
        for i, body_part in enumerate(body_parts):
            row = i // 2
            col = i % 2
            self.create_body_part_button(grid_frame, body_part, row, col)
    
    def create_body_part_button(self, parent, body_part, row, col):
        """Create large button for each body part"""
        data = self.exercises[body_part]
        
        # Button frame
        btn_frame = tk.Frame(parent, bg='white', relief='solid', bd=2, 
                            width=450, height=180, cursor='hand2')
        btn_frame.grid(row=row, column=col, padx=20, pady=20, sticky='nsew')
        btn_frame.grid_propagate(False)
        
        # Make it clickable
        btn_frame.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Icon - Large and prominent
        icon_label = tk.Label(btn_frame, text=data['icon'], font=('Arial', 64),
                              bg='white', fg=data['color'])
        icon_label.place(x=30, y=35)
        icon_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Body part name
        name_label = tk.Label(btn_frame, text=body_part.upper(), font=('Arial', 24, 'bold'),
                              bg='white', fg='#2c3e50')
        name_label.place(x=130, y=45)
        name_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Exercise count
        total_ex = sum(len(exs) for exs in data['exercises'].values())
        count_label = tk.Label(btn_frame, text=f"{total_ex} exercises", font=('Arial', 14),
                               bg='white', fg='#7f8c8d')
        count_label.place(x=130, y=85)
        count_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Difficulty badges
        badge_frame = tk.Frame(btn_frame, bg='white')
        badge_frame.place(x=130, y=120)
        
        levels = ['Beginner', 'Intermediate', 'Advanced']
        colors = ['#27ae60', '#f39c12', '#e74c3c']
        
        for level, color in zip(levels, colors):
            badge = tk.Label(badge_frame, text=level[0], font=('Arial', 14, 'bold'),
                            bg=color, fg='white', width=3, height=1)
            badge.pack(side='left', padx=5)
            badge.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
    
    def show_body_part_exercises(self, body_part):
        """Show exercises for selected body part"""
        self.clear_window()
        
        # Main container
        main = tk.Frame(self.root, bg='#f5f5f5')
        main.pack(fill='both', expand=True)
        
        # Header with back button
        header = tk.Frame(main, bg='#2c3e50', height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Button(header, text="← BACK TO HOME", font=('Arial', 12, 'bold'),
                 bg='#34495e', fg='white', padx=25, pady=10, bd=0, cursor='hand2',
                 command=self.show_homepage).pack(side='left', padx=20, pady=15)
        
        data = self.exercises[body_part]
        tk.Label(header, text=f"{data['icon']} {body_part.upper()} EXERCISES", 
                font=('Arial', 20, 'bold'), bg='#2c3e50', fg='white'
                ).pack(side='left', padx=20, pady=20)
        
        tk.Label(header, text=f"Welcome, {self.current_user[4]}!", 
                font=('Arial', 12), bg='#2c3e50', fg='#ecf0f1'
                ).pack(side='right', padx=20, pady=25)
        
        # Exercise display area with scroll
        canvas = tk.Canvas(main, bg='#f5f5f5', highlightthickness=0)
        scrollbar = tk.Scrollbar(main, orient='vertical', command=canvas.yview)
        scrollable = tk.Frame(canvas, bg='#f5f5f5')
        
        scrollable.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create three columns for difficulties
        columns_frame = tk.Frame(scrollable, bg='#f5f5f5')
        columns_frame.pack(fill='both', expand=True, pady=20, padx=20)
        
        # Configure grid for 3 equal columns
        for i in range(3):
            columns_frame.columnconfigure(i, weight=1, uniform='difficulty')
        
        # Create column headers and exercise lists
        difficulties = ['BEGINNER', 'INTERMEDIATE', 'ADVANCED']
        colors = ['#27ae60', '#f39c12', '#e74c3c']
        
        for i, (difficulty, color) in enumerate(zip(difficulties, colors)):
            # Column container
            col_container = tk.Frame(columns_frame, bg='white', relief='solid', bd=1)
            col_container.grid(row=0, column=i, padx=10, pady=5, sticky='nsew')
            
            # Header for column
            header_frame = tk.Frame(col_container, bg=color, height=50)
            header_frame.pack(fill='x')
            header_frame.pack_propagate(False)
            
            tk.Label(header_frame, text=difficulty, font=('Arial', 16, 'bold'),
                    bg=color, fg='white').pack(expand=True)
            
            # Content frame for exercises
            col_frame = tk.Frame(col_container, bg='white')
            col_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            # Add exercises
            level_key = 'Beginner' if difficulty == 'BEGINNER' else 'Intermediate' if difficulty == 'INTERMEDIATE' else 'Advanced'
            if level_key in data['exercises']:
                for ex in data['exercises'][level_key]:
                    self.create_exercise_card(col_frame, ex, level_key, color)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def create_exercise_card(self, parent, exercise, difficulty, color):
        """Create exercise card"""
        card = tk.Frame(parent, bg='#f8f9fa', relief='solid', bd=1, cursor='hand2')
        card.pack(fill='x', pady=5)
        
        # Bind click event to show instructions
        card.bind('<Button-1>', lambda e, ex=exercise, diff=difficulty, col=color: 
                  self.show_exercise_instructions(ex, diff, col))
        
        # Exercise name
        name_label = tk.Label(card, text=exercise['name'], font=('Arial', 13, 'bold'),
                             bg='#f8f9fa', fg=color)
        name_label.pack(pady=(8, 2))
        name_label.bind('<Button-1>', lambda e, ex=exercise, diff=difficulty, col=color: 
                        self.show_exercise_instructions(ex, diff, col))
        
        # Sets and reps
        info_label = tk.Label(card, text=f"{exercise['sets']} sets × {exercise['reps']} reps",
                             font=('Arial', 11), bg='#f8f9fa', fg='#2c3e50')
        info_label.pack()
        info_label.bind('<Button-1>', lambda e, ex=exercise, diff=difficulty, col=color: 
                        self.show_exercise_instructions(ex, diff, col))
        
        # Equipment
        equip_label = tk.Label(card, text=f"Equipment: {exercise['equipment']}",
                              font=('Arial', 10), bg='#f8f9fa', fg='#7f8c8d')
        equip_label.pack(pady=(0, 8))
        equip_label.bind('<Button-1>', lambda e, ex=exercise, diff=difficulty, col=color: 
                        self.show_exercise_instructions(ex, diff, col))
    
    def show_exercise_instructions(self, exercise, difficulty, color):
        """Show detailed exercise instructions"""
        dialog = tk.Toplevel(self.root)
        dialog.title(f"How to do: {exercise['name']}")
        dialog.geometry("550x650")
        dialog.configure(bg='white')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center on screen
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (550 // 2)
        y = (dialog.winfo_screenheight() // 2) - (650 // 2)
        dialog.geometry(f'550x650+{x}+{y}')
        
        # Header with exercise name
        header = tk.Frame(dialog, bg=color, height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text=exercise['name'], font=('Arial', 22, 'bold'),
                bg=color, fg='white').pack(expand=True)
        
        # Main content with scrollbar
        canvas = tk.Canvas(dialog, bg='white', highlightthickness=0)
        scrollbar = tk.Scrollbar(dialog, orient='vertical', command=canvas.yview)
        scrollable = tk.Frame(canvas, bg='white')
        
        scrollable.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Content
        content = tk.Frame(scrollable, bg='white')
        content.pack(fill='both', expand=True, padx=30, pady=20)
        
        # Exercise info card
        info_card = tk.Frame(content, bg='#f8f9fa', relief='solid', bd=1)
        info_card.pack(fill='x', pady=10)
        
        tk.Label(info_card, text=f"Difficulty: {difficulty}", font=('Arial', 14, 'bold'),
                bg='#f8f9fa', fg=color).pack(pady=5)
        
        tk.Label(info_card, text=f"Sets: {exercise['sets']}  |  Reps: {exercise['reps']}", 
                font=('Arial', 12), bg='#f8f9fa', fg='#2c3e50').pack(pady=2)
        
        tk.Label(info_card, text=f"Equipment: {exercise['equipment']}", 
                font=('Arial', 12), bg='#f8f9fa', fg='#2c3e50').pack(pady=5)
        
        # Separator
        tk.Frame(content, bg='#e0e0e0', height=2).pack(fill='x', pady=15)
        
        # Step-by-step instructions
        tk.Label(content, text="📋 STEP-BY-STEP INSTRUCTIONS", font=('Arial', 16, 'bold'),
                bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 10))
        
        if 'instructions' in exercise:
            for i, instruction in enumerate(exercise['instructions'], 1):
                instr_frame = tk.Frame(content, bg='white')
                instr_frame.pack(fill='x', pady=3)
                
                tk.Label(instr_frame, text=f"{i}.", font=('Arial', 12, 'bold'),
                        bg='white', fg=color, width=3).pack(side='left')
                
                tk.Label(instr_frame, text=instruction, font=('Arial', 11),
                        bg='white', fg='#34495e', wraplength=400, justify='left'
                        ).pack(side='left', fill='x', expand=True)
        
        # Separator
        tk.Frame(content, bg='#e0e0e0', height=2).pack(fill='x', pady=15)
        
        # Pro Tips
        tk.Label(content, text="💡 PRO TIPS", font=('Arial', 16, 'bold'),
                bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 10))
        
        tips = [
            "• Keep your core engaged throughout the movement",
            "• Breathe steadily - exhale during the hard part",
            "• Focus on form over speed or weight",
            "• Stop immediately if you feel sharp pain",
            "• Stay hydrated and rest between sets"
        ]
        
        for tip in tips:
            tk.Label(content, text=tip, font=('Arial', 11),
                    bg='white', fg='#34495e', anchor='w').pack(anchor='w', pady=2)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Close button
        btn_frame = tk.Frame(dialog, bg='white')
        btn_frame.pack(fill='x', padx=30, pady=15)
        
        tk.Button(btn_frame, text="CLOSE", font=('Arial', 12, 'bold'),
                 bg='#3498db', fg='white', padx=40, pady=8, bd=0, cursor='hand2',
                 command=dialog.destroy).pack()

def main():
    root = tk.Tk()
    app = PowerTrackApp(root)
    
    # Directly show homepage (auto-login with demo user)
    app.show_homepage()
    
    root.mainloop()

if __name__ == "__main__":
    main()