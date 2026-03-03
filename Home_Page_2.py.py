import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class PowerTrackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PowerTrack - Home Workout App")
        self.root.geometry("1400x850")
        self.root.configure(bg='#f5f5f5')
        
        # Demo user (no database)
        self.demo_user = {
            'id': 1,
            'username': 'demo',
            'email': 'demo@example.com',
            'full_name': 'Demo User',
            'age': 25,
            'weight': 70,
            'height': 175,
            'experience': 'Intermediate'
        }
        self.current_user = self.demo_user
        
        # Load exercise data - ONLY ARMS, CORE, FULL BODY
        self.load_exercise_data()
        
        # Show homepage directly
        self.show_homepage()
    
    def load_exercise_data(self):
        """Load exercise data - ONLY ARMS, CORE, FULL BODY"""
        self.exercises = {
            'Arms': {
                'icon': '💪',
                'color': '#FF9F1C',
                'exercises': {
                    'Beginner': [
                        {'name': 'Tricep Dips (chair)', 'sets': '3', 'reps': '10-12', 'equipment': 'Chair', 
                         'description': 'Use chair for tricep development',
                         'instructions': [
                             '1. Sit on edge of chair, hands beside hips',
                             '2. Walk feet forward, supporting weight on hands',
                             '3. Lower body by bending elbows to 90°',
                             '4. Push back up to starting position',
                             '5. Keep back close to chair throughout'
                         ]},
                        {'name': 'Arm Circles', 'sets': '3', 'reps': '30 sec', 'equipment': 'None', 
                         'description': 'Warm-up for shoulders and arms',
                         'instructions': [
                             '1. Stand with arms extended straight out',
                             '2. Make small circles forward for 15 seconds',
                             '3. Make small circles backward for 15 seconds',
                             '4. Gradually increase circle size',
                             '5. Keep shoulders relaxed'
                         ]},
                        {'name': 'Wall Pushaways', 'sets': '3', 'reps': '15', 'equipment': 'Wall', 
                         'description': 'Beginner tricep exercise',
                         'instructions': [
                             '1. Stand facing wall, arms length away',
                             '2. Place palms on wall at shoulder height',
                             '3. Lean toward wall bending elbows',
                             '4. Push back forcefully',
                             '5. Focus on tricep engagement'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Diamond Push-ups', 'sets': '3', 'reps': '8-12', 'equipment': 'Mat', 
                         'description': 'Tricep-focused push-up',
                         'instructions': [
                             '1. Form diamond shape with thumbs and index fingers',
                             '2. Place hands directly under chest',
                             '3. Lower chest toward hands, elbows close',
                             '4. Push up explosively',
                             '5. Keep core tight throughout'
                         ]},
                        {'name': 'Close Grip Push-ups', 'sets': '3', 'reps': '10-12', 'equipment': 'Mat', 
                         'description': 'Arms close together',
                         'instructions': [
                             '1. Place hands closer than shoulder width',
                             '2. Keep elbows tucked close to body',
                             '3. Lower chest toward ground',
                             '4. Push up focusing on triceps',
                             '5. Maintain straight body line'
                         ]},
                        {'name': 'Bodyweight Tricep Extensions', 'sets': '3', 'reps': '10', 'equipment': 'Chair', 
                         'description': 'Isolated tricep movement',
                         'instructions': [
                             '1. Sit on ground, hands on chair behind',
                             '2. Lift hips off ground',
                             '3. Lower by bending elbows to 90°',
                             '4. Push back up using triceps',
                             '5. Keep shoulders down'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Archer Push-ups', 'sets': '3', 'reps': '6-8', 'equipment': 'Mat', 
                         'description': 'Unilateral arm strength',
                         'instructions': [
                             '1. Start with wide hand position',
                             '2. Shift weight to right side',
                             '3. Bend right arm, keep left straight',
                             '4. Push back to center',
                             '5. Alternate sides each rep'
                         ]},
                        {'name': 'One-arm Push-ups', 'sets': '3', 'reps': '5-8', 'equipment': 'Mat', 
                         'description': 'Ultimate arm strength',
                         'instructions': [
                             '1. Spread feet wide for balance',
                             '2. Place one hand behind back',
                             '3. Lower chest with control',
                             '4. Push up using single arm',
                             '5. Keep body straight'
                         ]},
                        {'name': 'Planche Push-ups', 'sets': '3', 'reps': '5-8', 'equipment': 'Mat', 
                         'description': 'Advanced shoulder strength',
                         'instructions': [
                             '1. Lean shoulders far forward',
                             '2. Hands placed near hips',
                             '3. Lower chest toward ground',
                             '4. Push back up explosively',
                             '5. Requires extreme strength'
                         ]},
                    ]
                }
            },
            'Core': {
                'icon': '🔥',
                'color': '#F28482',
                'exercises': {
                    'Beginner': [
                        {'name': 'Plank', 'sets': '3', 'reps': '30 sec', 'equipment': 'Mat', 
                         'description': 'Foundation core exercise',
                         'instructions': [
                             '1. Start on forearms and toes',
                             '2. Body forms straight line from head to heels',
                             '3. Engage core, squeeze glutes',
                             '4. Hold position, breathe steadily',
                             '5. Don\'t let hips sag'
                         ]},
                        {'name': 'Crunches', 'sets': '3', 'reps': '15', 'equipment': 'Mat', 
                         'description': 'Basic abdominal exercise',
                         'instructions': [
                             '1. Lie on back, knees bent, feet flat',
                             '2. Place hands behind head gently',
                             '3. Curl shoulders off mat',
                             '4. Squeeze abs at top',
                             '5. Lower with control'
                         ]},
                        {'name': 'Dead Bug', 'sets': '3', 'reps': '10 each', 'equipment': 'Mat', 
                         'description': 'Core stability exercise',
                         'instructions': [
                             '1. Lie on back, arms up, legs in table top',
                             '2. Press lower back into mat',
                             '3. Lower right arm and left leg',
                             '4. Return to center',
                             '5. Alternate sides'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Side Plank', 'sets': '3', 'reps': '30 sec each', 'equipment': 'Mat', 
                         'description': 'Oblique focus',
                         'instructions': [
                             '1. Lie on side, on forearm',
                             '2. Stack feet, lift hips',
                             '3. Body forms straight line',
                             '4. Hold position',
                             '5. Switch sides'
                         ]},
                        {'name': 'Bicycle Crunches', 'sets': '3', 'reps': '20', 'equipment': 'Mat', 
                         'description': 'Rotational core work',
                         'instructions': [
                             '1. Lie back, hands behind head',
                             '2. Bring right knee to left elbow',
                             '3. Alternate sides in pedaling motion',
                             '4. Keep shoulders off ground',
                             '5. Controlled movement'
                         ]},
                        {'name': 'Leg Raises', 'sets': '3', 'reps': '12-15', 'equipment': 'Mat', 
                         'description': 'Lower ab focus',
                         'instructions': [
                             '1. Lie on back, legs straight',
                             '2. Hands under hips for support',
                             '3. Raise legs to 90°',
                             '4. Lower with control',
                             '5. Don\'t arch back'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Dragon Flag', 'sets': '3', 'reps': '8-10', 'equipment': 'Bench', 
                         'description': 'Bruce Lee classic',
                         'instructions': [
                             '1. Lie on bench, grip behind head',
                             '2. Raise legs and hips straight up',
                             '3. Lower body slowly with control',
                             '4. Keep body straight throughout',
                             '5. Extreme core strength required'
                         ]},
                        {'name': 'Windshield Wipers', 'sets': '3', 'reps': '10 each', 'equipment': 'Mat', 
                         'description': 'Oblique challenge',
                         'instructions': [
                             '1. Lie back, arms out, legs up',
                             '2. Lower legs to right side',
                             '3. Return to center',
                             '4. Lower to left side',
                             '5. Keep shoulders on ground'
                         ]},
                        {'name': 'V-ups', 'sets': '3', 'reps': '12-15', 'equipment': 'Mat', 
                         'description': 'Full core engagement',
                         'instructions': [
                             '1. Lie flat, arms overhead',
                             '2. Simultaneously raise arms and legs',
                             '3. Touch toes at top',
                             '4. Lower with control',
                             '5. Form V shape at top'
                         ]},
                    ]
                }
            },
            'Full Body': {
                'icon': '⚡',
                'color': '#6C4F9C',
                'exercises': {
                    'Beginner': [
                        {'name': 'Jumping Jacks', 'sets': '3', 'reps': '30 sec', 'equipment': 'None', 
                         'description': 'Classic cardio warm-up',
                         'instructions': [
                             '1. Stand with feet together, arms at sides',
                             '2. Jump feet out while raising arms overhead',
                             '3. Jump back to starting position',
                             '4. Maintain steady rhythm',
                             '5. Land softly on feet'
                         ]},
                        {'name': 'High Knees', 'sets': '3', 'reps': '30 sec', 'equipment': 'None', 
                         'description': 'Cardio and coordination',
                         'instructions': [
                             '1. Run in place',
                             '2. Drive knees up to waist level',
                             '3. Pump arms vigorously',
                             '4. Keep quick pace',
                             '5. Land softly'
                         ]},
                        {'name': 'Bodyweight Squats', 'sets': '3', 'reps': '12', 'equipment': 'None', 
                         'description': 'Foundation leg exercise',
                         'instructions': [
                             '1. Stand feet shoulder-width',
                             '2. Sit back like sitting in chair',
                             '3. Keep chest up, back straight',
                             '4. Lower until thighs parallel',
                             '5. Drive through heels to stand'
                         ]},
                    ],
                    'Intermediate': [
                        {'name': 'Burpees', 'sets': '3', 'reps': '8-10', 'equipment': 'None', 
                         'description': 'Full body explosive move',
                         'instructions': [
                             '1. Squat down, place hands on ground',
                             '2. Jump feet back to plank',
                             '3. Perform push-up (optional)',
                             '4. Jump feet forward to hands',
                             '5. Explode up with jump'
                         ]},
                        {'name': 'Mountain Climbers', 'sets': '3', 'reps': '30 sec', 'equipment': 'Mat', 
                         'description': 'Cardio and core',
                         'instructions': [
                             '1. Start in plank position',
                             '2. Drive right knee toward chest',
                             '3. Quickly switch legs',
                             '4. Keep hips down',
                             '5. Increase pace'
                         ]},
                        {'name': 'Squat Thrusts', 'sets': '3', 'reps': '10-12', 'equipment': 'None', 
                         'description': 'Burpee variation',
                         'instructions': [
                             '1. Squat, hands on ground',
                             '2. Jump back to plank',
                             '3. Jump feet back to hands',
                             '4. Stand up',
                             '5. Repeat quickly'
                         ]},
                    ],
                    'Advanced': [
                        {'name': 'Burpee + Push-up', 'sets': '3', 'reps': '8-10', 'equipment': 'None', 
                         'description': 'Advanced full body',
                         'instructions': [
                             '1. Perform full burpee',
                             '2. Add push-up at bottom position',
                             '3. Explode up with jump',
                             '4. Full body engagement',
                             '5. Maintain form'
                         ]},
                        {'name': 'Spiderman Push-ups', 'sets': '3', 'reps': '8-10', 'equipment': 'Mat', 
                         'description': 'Dynamic full body',
                         'instructions': [
                             '1. Start in push-up position',
                             '2. Lower, bring knee to same-side elbow',
                             '3. Push up, return leg',
                             '4. Alternate sides',
                             '5. Engages entire body'
                         ]},
                        {'name': 'Jump Lunges', 'sets': '3', 'reps': '12 each', 'equipment': 'None', 
                         'description': 'Explosive leg power',
                         'instructions': [
                             '1. Start in lunge position',
                             '2. Jump explosively and switch legs',
                             '3. Land softly in opposite lunge',
                             '4. Keep chest up',
                             '5. Controlled landing'
                         ]},
                    ]
                }
            }
        }
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_homepage(self):
        """Display homepage with Arms, Core, and Full Body only"""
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
        
        tk.Label(header, text=f"Welcome, {self.current_user['full_name']}!", 
                font=('Arial', 14), bg='#2c3e50', fg='#ecf0f1'
                ).pack(side='right', padx=20, pady=25)
        
        # Content area
        content = tk.Frame(main, bg='#f5f5f5')
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(content, text="CHOOSE YOUR WORKOUT", font=('Arial', 28, 'bold'),
                bg='#f5f5f5', fg='#2c3e50').pack(pady=(0, 30))
        
        # Body parts grid (3 body parts in a column)
        grid_frame = tk.Frame(content, bg='#f5f5f5')
        grid_frame.pack(expand=True)
        
        # Configure grid - single column
        grid_frame.columnconfigure(0, weight=1, uniform='col')
        
        # Create large body part buttons for Arms, Core, Full Body
        body_parts = ['Arms', 'Core', 'Full Body']
        for i, body_part in enumerate(body_parts):
            self.create_body_part_button(grid_frame, body_part, i, 0)
    
    def create_body_part_button(self, parent, body_part, row, col):
        """Create large button for each body part"""
        data = self.exercises[body_part]
        
        # Button frame
        btn_frame = tk.Frame(parent, bg='white', relief='solid', bd=2, 
                            width=600, height=150, cursor='hand2')
        btn_frame.grid(row=row, column=col, padx=20, pady=15, sticky='nsew')
        btn_frame.grid_propagate(False)
        
        # Make it clickable
        btn_frame.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Icon
        icon_label = tk.Label(btn_frame, text=data['icon'], font=('Arial', 56),
                              bg='white', fg=data['color'])
        icon_label.place(x=40, y=35)
        icon_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Body part name
        name_label = tk.Label(btn_frame, text=body_part.upper(), font=('Arial', 24, 'bold'),
                              bg='white', fg='#2c3e50')
        name_label.place(x=140, y=40)
        name_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Exercise count
        total_ex = sum(len(exs) for exs in data['exercises'].values())
        count_label = tk.Label(btn_frame, text=f"{total_ex} exercises", font=('Arial', 14),
                               bg='white', fg='#7f8c8d')
        count_label.place(x=140, y=80)
        count_label.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
        
        # Difficulty badges
        badge_frame = tk.Frame(btn_frame, bg='white')
        badge_frame.place(x=140, y=110)
        
        levels = ['B', 'I', 'A']
        colors = ['#27ae60', '#f39c12', '#e74c3c']
        level_names = ['Beginner', 'Intermediate', 'Advanced']
        
        for level, color, name in zip(levels, colors, level_names):
            badge = tk.Label(badge_frame, text=level, font=('Arial', 14, 'bold'),
                            bg=color, fg='white', width=3, height=1)
            badge.pack(side='left', padx=5)
            badge.bind('<Button-1>', lambda e, b=body_part: self.show_body_part_exercises(b))
            
            # Tooltip on hover
            badge.bind('<Enter>', lambda e, n=name: self.show_tooltip(e, n))
            badge.bind('<Leave>', lambda e: self.hide_tooltip())
    
    def show_tooltip(self, event, text):
        """Show tooltip on hover"""
        x = event.widget.winfo_rootx() + 20
        y = event.widget.winfo_rooty() + 20
        self.tooltip = tk.Toplevel(event.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        label = tk.Label(self.tooltip, text=text, bg='#2c3e50', fg='white',
                        font=('Arial', 10), padx=5, pady=2)
        label.pack()
    
    def hide_tooltip(self):
        """Hide tooltip"""
        if hasattr(self, 'tooltip'):
            self.tooltip.destroy()
    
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
        
        tk.Label(header, text=f"Welcome, {self.current_user['full_name']}!", 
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
            col_container = tk.Frame(columns_frame, bg='white', relief='solid', bd=2)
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
    root.mainloop()

if __name__ == "__main__":
    main()